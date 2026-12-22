import SwiftUI

struct AuthFlow: UIViewControllerRepresentable {
    let email: String
    let finish: (String) -> Void

    func makeUIViewController(context: Context) -> AuthController {
        let controller = AuthController()
        controller.initialEmail = email
        controller.finish = finish
        return controller
    }

    func updateUIViewController(_ controller: AuthController, context: Context) {}
}
