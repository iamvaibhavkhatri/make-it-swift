import SwiftUI

@main
struct AuthSample: App {
    private struct LoginRequest: Identifiable {
        let id = UUID()
        let email: String
    }

    @State private var request: LoginRequest?
    @State private var result = "Signed out"
    @State private var email = ""

    var body: some Scene {
        WindowGroup {
            VStack(spacing: 16) {
                Text(result)
                AccountEmail(email: $email)
                ActionButton(title: "Open login") { request = LoginRequest(email: email) }
            }
            .padding()
            .fullScreenCover(item: $request) { login in
                AuthFlow(email: login.email) { outcome in
                    result = outcome
                    request = nil
                }
            }
        }
    }
}

struct AccountEmail: View {
    @Binding var email: String

    var body: some View {
        TextField("Email", text: $email)
            .textInputAutocapitalization(.never)
            .autocorrectionDisabled()
            .keyboardType(.emailAddress)
            .textFieldStyle(.roundedBorder)
    }
}

struct ActionButton: View {
    let title: String
    let action: () -> Void

    var body: some View {
        Button(title, action: action).buttonStyle(.borderedProminent)
    }
}
