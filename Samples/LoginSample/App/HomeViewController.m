#import "LoginViewController.h"

@interface HomeViewController : UIViewController <LoginDelegate>
@property (nonatomic, strong) UILabel *statusLabel;
@end

@implementation HomeViewController

- (void)viewDidLoad {
    [super viewDidLoad];
    self.view.backgroundColor = UIColor.systemBackgroundColor;
    self.statusLabel = [[UILabel alloc] init];
    self.statusLabel.font = [UIFont preferredFontForTextStyle:UIFontTextStyleTitle2];
    self.statusLabel.text = @"Signed out";
    self.statusLabel.accessibilityIdentifier = @"loginResult";

    UIButton *open = [UIButton buttonWithConfiguration:UIButtonConfiguration.filledButtonConfiguration
                                       primaryAction:nil];
    [open setTitle:@"Open login" forState:UIControlStateNormal];
    [open addTarget:self action:@selector(openLogin) forControlEvents:UIControlEventTouchUpInside];

    UIStackView *stack = [[UIStackView alloc] initWithArrangedSubviews:@[self.statusLabel, open]];
    stack.axis = UILayoutConstraintAxisVertical;
    stack.alignment = UIStackViewAlignmentCenter;
    stack.spacing = 20;
    stack.translatesAutoresizingMaskIntoConstraints = NO;
    [self.view addSubview:stack];
    [NSLayoutConstraint activateConstraints:@[
        [stack.centerXAnchor constraintEqualToAnchor:self.view.centerXAnchor],
        [stack.centerYAnchor constraintEqualToAnchor:self.view.centerYAnchor]
    ]];
}

- (void)openLogin {
    [self performSegueWithIdentifier:@"ShowLogin" sender:self];
}

- (void)prepareForSegue:(UIStoryboardSegue *)segue sender:(id)sender {
    if ([segue.identifier isEqualToString:@"ShowLogin"]) {
        LoginViewController *login = segue.destinationViewController;
        login.delegate = self;
    }
}

- (void)finishWithMessage:(NSString *)message {
    self.statusLabel.text = message;
    [self dismissViewControllerAnimated:YES completion:nil];
}

- (void)loginDidSucceed {
    [self finishWithMessage:@"Signed in"];
}

- (void)loginDidFail {
    [self finishWithMessage:@"Invalid credentials"];
}

- (void)loginDidCancel {
    [self finishWithMessage:@"Login cancelled"];
}

@end
