#import <Foundation/Foundation.h>

NS_ASSUME_NONNULL_BEGIN
@interface RecoverySDK : NSObject
+ (BOOL)requestReset:(NSString *)email;
@end
NS_ASSUME_NONNULL_END
