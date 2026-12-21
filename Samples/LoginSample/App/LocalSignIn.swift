import Foundation

/// Fixed inputs for the migration fixture. No account or network access.
@objc final class LocalSignIn: NSObject {
    @objc static func accepts(_ username: String, password: String) -> Bool {
        username == "demo" && password == "1234"
    }
}
