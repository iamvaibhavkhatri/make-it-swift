#import "AuthController.h"
#import "PasswordRule.h"
#import <RecoverySDK/RecoverySDK.h>

typedef NS_ENUM(NSInteger, Route) { Login, Register, Recover };

@implementation AuthController {
    UITextField *_email;
    UITextField *_password;
    PasswordRule *_rule;
    UILabel *_error;
    UIStackView *_stack;
    Route _route;
}

- (void)viewDidLoad {
    [super viewDidLoad];
    self.view.backgroundColor = UIColor.systemBackgroundColor;
    _email = [UITextField new];
    _email.placeholder = @"Email";
    _email.accessibilityIdentifier = @"authEmail";
    _email.keyboardType = UIKeyboardTypeEmailAddress;
    _email.autocapitalizationType = UITextAutocapitalizationTypeNone;
    _email.autocorrectionType = UITextAutocorrectionTypeNo;
    _email.borderStyle = UITextBorderStyleRoundedRect;
    _email.text = self.initialEmail;
    _password = [UITextField new];
    _password.placeholder = @"Password";
    _password.secureTextEntry = YES;
    _password.textContentType = UITextContentTypePassword;
    _password.borderStyle = UITextBorderStyleRoundedRect;
    _rule = [PasswordRule new];
    _error = [UILabel new];
    _stack = [UIStackView new];
    _stack.axis = UILayoutConstraintAxisVertical;
    _stack.spacing = 12;
    _stack.translatesAutoresizingMaskIntoConstraints = NO;
    [self.view addSubview:_stack];
    [NSLayoutConstraint activateConstraints:@[
        [_stack.topAnchor constraintEqualToAnchor:self.view.safeAreaLayoutGuide.topAnchor constant:16],
        [_stack.leadingAnchor constraintEqualToAnchor:self.view.leadingAnchor constant:20],
        [_stack.trailingAnchor constraintEqualToAnchor:self.view.trailingAnchor constant:-20]
    ]];
    [self show:Login];
}

- (void)addButton:(NSString *)title action:(SEL)action {
    UIButton *button = [UIButton buttonWithType:UIButtonTypeSystem];
    [button setTitle:title forState:UIControlStateNormal];
    [button addTarget:self action:action forControlEvents:UIControlEventTouchUpInside];
    [_stack addArrangedSubview:button];
}

- (void)show:(Route)route {
    _route = route;
    _password.text = @"";
    _error.text = @"";
    for (UIView *item in _stack.arrangedSubviews) [item removeFromSuperview];
    [_stack addArrangedSubview:_email];
    if (route != Recover) [_stack addArrangedSubview:_password];
    if (route == Register) [_stack addArrangedSubview:_rule];
    [_stack addArrangedSubview:_error];
    [self addButton:@[@"Sign in", @"Create account", @"Send link"][route] action:@selector(submit)];
    if (route == Login) {
        [self addButton:@"Register" action:@selector(registerUser)];
        [self addButton:@"Forgot password" action:@selector(recover)];
        [self addButton:@"Cancel" action:@selector(cancel)];
    } else {
        [self addButton:@"Back" action:@selector(back)];
    }
}

- (void)registerUser { [self show:Register]; }
- (void)recover { [self show:Recover]; }
- (void)back { [self show:Login]; }
- (void)cancel { self.finish(@"Cancelled"); }

- (void)submit {
    NSString *email = _email.text;
    if (![email containsString:@"@"]) {
        _error.text = @"Invalid email";
        return;
    }
    switch (_route) {
        case Login:
            if ([email isEqualToString:@"demo@example.com"] && [_password.text isEqualToString:@"secret"])
                self.finish(@"Signed in");
            else _error.text = @"Invalid credentials";
            break;
        case Register:
            if (![_rule accepts:_password.text]) _error.text = @"Password too short";
            else if ([email isEqualToString:@"demo@example.com"]) _error.text = @"Already registered";
            else self.finish(@"Account created");
            break;
        case Recover:
            if ([RecoverySDK requestReset:email]) self.finish(@"Link sent");
            else _error.text = @"Recovery unavailable";
            break;
    }
}
@end
