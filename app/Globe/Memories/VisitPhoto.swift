import SwiftUI
import PhotosUI
import CoreTransferable
import UniformTypeIdentifiers

/// Consume the temporary file within its transfer scope. Only the reduced
/// pixels cross back to the view, even for a large HEIC or panorama.
nonisolated private struct VisitPhoto: Transferable {
    let jpeg: Data

    static var transferRepresentation: some TransferRepresentation {
        FileRepresentation(importedContentType: .image) { received in
            try Task.checkCancellation()
            return VisitPhoto(jpeg: try VisitPhotoStore.thumbnail(from: received.file))
        }
    }
}

struct VisitPhotoButton: View {
    let visit: Trip
    let pause: () -> Void
    @State private var showing = false
    @State private var image: UIImage?
    @State private var unreadable = false
    @State private var loading = true

    var body: some View {
        Button {
            pause()
            showing = true
        } label: {
            Group {
                if let image {
                    Image(uiImage: image)
                        .resizable().scaledToFill()
                        .frame(width: 40, height: 40).clipShape(Circle())
                } else {
                    Image(systemName: unreadable ? "exclamationmark.triangle" : "photo.badge.plus")
                }
            }
            .frame(width: 44, height: 44)
            .glassEffect(.regular.interactive(), in: Circle())
        }
        .buttonStyle(.plain)
        .accessibilityLabel(image == nil && !unreadable ? "Add a photo to \(visit.city.name)" : "Photo from \(visit.city.name)")
        .disabled(loading)
        .task {
            guard SampleHistory.shared.canUsePhotos else { return }
            defer { loading = false }
            do {
                if let data = try await Self.read(visit.photoID) {
                    try Task.checkCancellation()
                    image = UIImage(data: data)
                    unreadable = image == nil
                }
            } catch { unreadable = !Task.isCancelled }
        }
        .sheet(isPresented: $showing) {
            VisitPhotoSheet(visit: visit, image: $image, unreadable: $unreadable)
        }
    }

    fileprivate static func read(_ key: String) async throws -> Data? {
        try await Task.detached(priority: .userInitiated) {
            try VisitPhotoStore.load(visitID: key)
        }.value
    }
}

struct VisitPhotoEditor: View {
    let visit: Trip
    @State private var image: UIImage?
    @State private var unreadable = false
    @State private var loading = true

    var body: some View {
        Group {
            if loading {
                ProgressView("Loading photo…")
            } else {
                VisitPhotoSheet(visit: visit, image: $image, unreadable: $unreadable)
            }
        }
        .task {
            guard SampleHistory.shared.canUsePhotos else { return }
            defer { loading = false }
            do {
                if let data = try await VisitPhotoButton.read(visit.photoID) {
                    try Task.checkCancellation()
                    image = UIImage(data: data)
                    unreadable = image == nil
                }
            } catch { unreadable = !Task.isCancelled }
        }
    }
}

private struct VisitPhotoSheet: View {
    let visit: Trip
    @Binding var image: UIImage?
    @Binding var unreadable: Bool
    @Environment(\.dismiss) private var dismiss
    @State private var selection: PhotosPickerItem?
    @State private var problem: String?
    @State private var confirmRemoval = false

    private var hasCopy: Bool { image != nil || unreadable }
    private var busy: Bool { selection != nil }

    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(spacing: 18) {
                    Text("\(visit.country) · \(visit.stampLabel)").foregroundStyle(.secondary)
                    if let image {
                        Image(uiImage: image)
                            .resizable().scaledToFit()
                            .frame(maxHeight: 420)
                            .clipShape(RoundedRectangle(cornerRadius: 18))
                            .accessibilityLabel("Your photo from \(visit.city.name)")
                    } else {
                        Image(visit.artwork)
                            .resizable().scaledToFit().frame(height: 144)
                            .accessibilityHidden(true)
                        if unreadable { Text("The saved copy couldn’t be opened.").foregroundStyle(.orange) }
                    }
                    Text("Your journal saves a smaller copy on this iPhone without location tags. The original stays in Photos. Shared passport pages leave photos out.")
                        .font(.callout)
                        .foregroundStyle(.secondary)
                        .multilineTextAlignment(.center)
                    if let problem {
                        Text(problem).font(.callout).foregroundStyle(.orange)
                    }
                    if busy {
                        ProgressView("Preparing photo…")
                        Button("Cancel import") { selection = nil }
                    } else {
                        let title = hasCopy ? "Replace photo" : "Choose photo"
                        PhotosPicker(selection: $selection, matching: .images) {
                            Label(title, systemImage: "photo")
                                .frame(maxWidth: .infinity, minHeight: 44)
                        }
                        .buttonStyle(.glassProminent)
                        .tint(Color(hex: 0x236BB8))
                        if hasCopy {
                            Button("Remove photo", role: .destructive) { confirmRemoval = true }
                                .frame(minHeight: 44)
                        }
                    }
                }
                .padding(22)
            }
            .navigationTitle(visit.city.name)
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .confirmationAction) {
                    Button("Done") {
                        selection = nil
                        dismiss()
                    }
                }
            }
            .confirmationDialog("Remove this journal copy?", isPresented: $confirmRemoval, titleVisibility: .visible) {
                Button("Remove photo", role: .destructive) {
                    do {
                        guard SampleHistory.shared.canUsePhotos,
                              Trip.visits.contains(where: { $0.photoID == visit.photoID }) else { return }
                        try VisitPhotoStore.remove(visitID: visit.photoID)
                        image = nil
                        unreadable = false
                        problem = nil
                    } catch { problem = "Couldn’t remove the journal copy. Try again." }
                }
            } message: {
                Text("Your original photo stays in Photos.")
            }
            .task(id: selection) { [selection] in
                guard let selection else { return }
                problem = nil
                do {
                    guard let copy = try await selection.loadTransferable(type: VisitPhoto.self),
                          let preview = UIImage(data: copy.jpeg) else { throw CocoaError(.fileReadCorruptFile) }
                    try Task.checkCancellation()
                    guard self.selection == selection, SampleHistory.shared.canUsePhotos,
                          Trip.visits.contains(where: { $0.photoID == visit.photoID }) else { return }
                    try VisitPhotoStore.save(copy.jpeg, visitID: visit.photoID)
                    image = preview
                    unreadable = false
                } catch {
                    guard !Task.isCancelled, self.selection == selection else { return }
                    problem = "Couldn’t save the photo. Check that it’s downloaded to this iPhone and try again."
                }
                self.selection = nil
            }
        }
    }
}
