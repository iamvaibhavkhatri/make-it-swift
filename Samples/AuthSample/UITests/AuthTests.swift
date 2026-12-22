import XCTest

@MainActor
final class AuthTests: XCTestCase {
    private lazy var app = XCUIApplication()

    private func tap(_ name: String) {
        let button = app.buttons[name]
        XCTAssertTrue(button.waitForExistence(timeout: 5))
        button.tap()
    }

    private func expect(_ message: String) {
        XCTAssertTrue(app.staticTexts[message].waitForExistence(timeout: 5), message)
    }

    private func enter(_ text: String, into field: XCUIElement) {
        field.tap()
        if field.elementType == .secureTextField,
           app.buttons["GenerateStrongPasswordButton"].waitForExistence(timeout: 2) {
            app.buttons["xmark"].tap()
        }
        field.typeText(text)
    }

    private func open(_ address: String) {
        continueAfterFailure = false
        app.launch()
        enter(address, into: app.textFields.firstMatch)
        tap("Open login")
        XCTAssertTrue(app.secureTextFields.firstMatch.waitForExistence(timeout: 5))
    }

    func testLoginRetryCancelAndReopen() {
        open("demo@example.com")
        tap("Sign in")
        expect("Invalid credentials")
        enter("secret", into: app.secureTextFields.firstMatch)
        tap("Sign in")
        expect("Signed in")
        tap("Open login")
        tap("Sign in")
        expect("Invalid credentials")
        tap("Cancel")
        expect("Cancelled")
    }

    func testRegistrationBoundary() {
        open("new@example.com")
        tap("Register")
        expect("Use at least 6 characters")
        enter("abcde", into: app.secureTextFields.firstMatch)
        tap("Create account")
        expect("Password too short")
        app.secureTextFields.firstMatch.typeText("f")
        tap("Create account")
        expect("Account created")
    }

    func testDuplicateBackAndRecovery() {
        open("demo@example.com")
        tap("Register")
        enter("secret", into: app.secureTextFields.firstMatch)
        tap("Create account")
        expect("Already registered")
        tap("Back")
        tap("Sign in")
        expect("Invalid credentials")
        tap("Forgot password")
        XCTAssertFalse(app.secureTextFields.firstMatch.exists)
        tap("Send link")
        expect("Link sent")
    }

    func testRecoveryErrorsAndBack() {
        open("unknown")
        tap("Forgot password")
        tap("Send link")
        expect("Invalid email")
        enter("@example.com", into: app.textFields["authEmail"])
        tap("Send link")
        expect("Recovery unavailable")
        tap("Back")
        tap("Cancel")
        expect("Cancelled")
    }
}
