import SwiftUI

/// The export is a new drawing of the placed page. Its only image inputs
/// are bundled sticker illustrations. It never captures the window or asks
/// the photo store for a thumbnail.
struct PassportShare: Identifiable {
    let id = UUID()
    let image: Image
    let count: Int

    @MainActor
    init?(trips: [Trip], sample: Bool, finish: VinylFinish) {
        guard !trips.isEmpty else { return nil }
        let layout = PassportLayout(size: CGSize(width: 390, height: 654), paperHeight: 62,
                                    count: trips.count, index: trips.count - 1)
        let print = VStack(spacing: 0) {
            PassportPage(layout: layout, collected: trips, waiting: nil, sample: sample,
                         finish: finish, lift: 0, ready: false, wave: 1,
                         action: {}, replay: { _ in }, exporting: true)
                .frame(width: 390, height: layout.page.maxY + 16)
            if sample {
                Text("SAMPLE JOURNAL").font(.caption2.bold()).tracking(2)
                    .foregroundStyle(.white).padding(.bottom, 14)
            }
        }
        .dynamicTypeSize(.large)
        .background(Color(hex: 0x10264A))
        let renderer = ImageRenderer(content: print)
        renderer.scale = 3
        guard let bitmap = renderer.uiImage else { return nil }
        image = Image(uiImage: bitmap)
        count = trips.count
    }
}

struct PassportSharePreview: View {
    let page: PassportShare
    @Environment(\.dismiss) private var dismiss

    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(spacing: 16) {
                    page.image.resizable().scaledToFit()
                        .frame(maxWidth: 315)
                        .clipShape(RoundedRectangle(cornerRadius: 20))
                        .accessibilityLabel("Page with \(page.count) stickers")
                    Text("Only the printed page shown here is shared. It includes the visit date and leaves out personal photos.")
                        .font(.subheadline)
                        .multilineTextAlignment(.center)
                }
                .padding()
            }
            .safeAreaInset(edge: .bottom) {
                ShareLink(item: page.image,
                          preview: SharePreview("My passport", image: page.image)) {
                    Label("Share page", systemImage: "square.and.arrow.up")
                        .font(.headline)
                        .frame(minHeight: 44)
                        .padding(.horizontal, 18)
                }
                .buttonStyle(.glassProminent)
                .tint(Color(hex: 0x2A66AD))
                .padding(.vertical, 8)
            }
            .navigationTitle("Preview page")
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .cancellationAction) {
                    Button("Cancel") { dismiss() }
                }
            }
        }
    }
}
