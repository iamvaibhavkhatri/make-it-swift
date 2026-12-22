#import "RecoverySDK.h"

// Offline vendor contract. No messages are sent.
@implementation RecoverySDK
+ (BOOL)requestReset:(NSString *)email {
    return [email isEqualToString:@"demo@example.com"];
}
@end
