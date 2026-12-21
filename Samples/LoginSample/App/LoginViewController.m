#import "LoginViewController.h"
#import "LoginSample-Swift.h"

@interface LoginViewController ()
@property (nonatomic, strong) UITextField *username;
@property (nonatomic, strong) UITextField *password;
@end

@implementation LoginViewController

- (void)viewDidLoad {
    [super viewDidLoad];
    self.view.backgroundColor = UIColor.systemBackgroundColor;
    UILabel *title = [[UILabel alloc] init];
    title.font = [UIFont preferredFontForTextStyle:UIFontTextStyleLargeTitle];
    title.text = @"Sign in";

    self.username = [[UITextField alloc] init];
    self.username.placeholder = @"Username";
    self.username.autocapitalizationType = UITextAutocapitalizationTypeNone;
    self.username.autocorrectionType = UITextAutocorrectionTypeNo;
    self.password = [[UITextField alloc] init];
    self.password.placeholder = @"Password";
    self.password.secureTextEntry = YES;
    for (UITextField *field in @[self.username, self.password]) {
        field.borderStyle = UITextBorderStyleRoundedRect;
        field.accessibilityIdentifier = field.placeholder;
    }

    UIButton *submit = [UIButton buttonWithConfiguration:UIButtonConfiguration.filledButtonConfiguration
                                          primaryAction:nil];
    [submit setTitle:@"Sign in" forState:UIControlStateNormal];
    [submit addTarget:self action:@selector(submit) forControlEvents:UIControlEventTouchUpInside];
    UIButton *cancel = [UIButton buttonWithType:UIButtonTypeSystem];
    [cancel setTitle:@"Cancel" forState:UIControlStateNormal];
    [cancel addTarget:self action:@selector(cancel) forControlEvents:UIControlEventTouchUpInside];

    UIStackView *stack = [[UIStackView alloc] initWithArrangedSubviews:@[
        title, self.username, self.password, submit, cancel
    ]];
    stack.axis = UILayoutConstraintAxisVertical;
    stack.spacing = 16;
    stack.translatesAutoresizingMaskIntoConstraints = NO;
    [self.view addSubview:stack];
    UILayoutGuide *safe = self.view.safeAreaLayoutGuide;
    [NSLayoutConstraint activateConstraints:@[
        [stack.leadingAnchor constraintEqualToAnchor:safe.leadingAnchor constant:28],
        [stack.trailingAnchor constraintEqualToAnchor:safe.trailingAnchor constant:-28],
        [stack.topAnchor constraintEqualToAnchor:safe.topAnchor constant:32]
    ]];
}

- (void)submit {
    if ([LocalSignIn accepts:self.username.text password:self.password.text]) {
        [self.delegate loginDidSucceed];
    } else {
        [self.delegate loginDidFail];
    }
}

- (void)cancel {
    [self.delegate loginDidCancel];
}

@end
