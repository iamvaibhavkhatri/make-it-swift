#import <UIKit/UIKit.h>

@protocol LoginDelegate <NSObject>
- (void)loginDidSucceed;
- (void)loginDidFail;
- (void)loginDidCancel;
@end

@interface LoginViewController : UIViewController
@property (nonatomic, weak) id<LoginDelegate> delegate;
@end
