#import "PasswordRule.h"

@implementation PasswordRule
- (instancetype)initWithFrame:(CGRect)frame {
    if ((self = [super initWithFrame:frame])) {
        self.text = @"Use at least 6 characters";
        self.font = [UIFont preferredFontForTextStyle:UIFontTextStyleFootnote];
        self.adjustsFontForContentSizeCategory = YES;
    }
    return self;
}

- (BOOL)accepts:(NSString *)password {
    return password.length >= 6;
}
@end
