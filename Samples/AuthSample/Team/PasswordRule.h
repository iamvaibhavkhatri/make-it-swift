#import <UIKit/UIKit.h>

@interface PasswordRule : UILabel
- (BOOL)accepts:(NSString *)password;
@end
