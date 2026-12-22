#import <UIKit/UIKit.h>

NS_ASSUME_NONNULL_BEGIN
@interface AuthController : UIViewController
@property (nonatomic, copy) NSString *initialEmail;
@property (nonatomic, copy) void (^finish)(NSString *result);
@end
NS_ASSUME_NONNULL_END
