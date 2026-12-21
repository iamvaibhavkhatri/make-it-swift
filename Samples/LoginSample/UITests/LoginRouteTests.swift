import XCTest

final class LoginRouteTests: XCTestCase {
    @MainActor
    func testSuccess() {
        checkRoute(password: "1234", expected: "Signed in")
    }

    @MainActor
    func testFailure() {
        checkRoute(password: "1235", expected: "Invalid credentials")
    }

    @MainActor
    func testCancellation() {
        checkRoute(password: nil, expected: "Login cancelled")
    }

    @MainActor
    private func checkRoute(password: String?, expected: String) {
        continueAfterFailure = false
        let app = XCUIApplication()
        app.launch()
        let open = app.buttons["Open login"]
        let result = app.staticTexts["loginResult"]
        XCTAssertTrue(open.waitForExistence(timeout: 10))
        XCTAssertEqual(result.label, "Signed out")
        open.tap()

        let username = app.textFields["Username"]
        XCTAssertTrue(username.waitForExistence(timeout: 5))
        if let password {
            username.tap()
            username.typeText("demo")
            let secret = app.secureTextFields["Password"]
            secret.tap()
            secret.typeText(password)
            app.buttons["Sign in"].tap()
        } else {
            app.buttons["Cancel"].tap()
        }

        XCTAssertTrue(open.waitForExistence(timeout: 5))
        XCTAssertEqual(result.label, expected)
    }
}
