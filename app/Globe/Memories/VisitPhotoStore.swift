import Foundation
import ImageIO
import UniformTypeIdentifiers

/// One derived image per personal visit. Neither the picker URL nor a library
/// identifier is retained. The app never writes into the Photos library.
nonisolated enum VisitPhotoStore {
    private static var directory: URL {
        URL.applicationSupportDirectory.appending(path: "VisitPhotos-v1", directoryHint: .isDirectory)
    }

    private static func filename(_ visitID: String) -> String {
        // Catalogue IDs include punctuation and accented names. Restrict paths
        // to lowercase hex to avoid separators and case-insensitive aliases.
        visitID.utf8.map { String(format: "%02x", $0) }.joined() + ".jpg"
    }

    private static func url(_ visitID: String) -> URL {
        directory.appending(path: filename(visitID))
    }

    /// Decode straight to a bounded, orientation-correct raster. Start a new
    /// JPEG from pixels so no source dictionaries (GPS, EXIF, IPTC) follow it.
    static func thumbnail(from sourceURL: URL) throws -> Data {
        let options: [CFString: Any] = [
            kCGImageSourceThumbnailMaxPixelSize: 1440,
            kCGImageSourceCreateThumbnailFromImageAlways: true,
            kCGImageSourceCreateThumbnailWithTransform: true,
            kCGImageSourceShouldCacheImmediately: true
        ]
        let output = NSMutableData()
        guard let source = CGImageSourceCreateWithURL(sourceURL as CFURL, nil),
              let image = CGImageSourceCreateThumbnailAtIndex(source, 0, options as CFDictionary),
              let destination = CGImageDestinationCreateWithData(
                  output as CFMutableData, UTType.jpeg.identifier as CFString, 1, nil
              ) else { throw CocoaError(.fileReadCorruptFile) }
        CGImageDestinationAddImage(destination, image, [kCGImageDestinationLossyCompressionQuality: 0.84] as CFDictionary)
        guard CGImageDestinationFinalize(destination) else { throw CocoaError(.fileWriteUnknown) }
        return output as Data
    }

    static func save(_ jpeg: Data, visitID: String) throws {
        var folder = directory
        try FileManager.default.createDirectory(at: folder, withIntermediateDirectories: true)
        var values = URLResourceValues()
        values.isExcludedFromBackup = true
        try folder.setResourceValues(values)
        #if os(iOS)
        try jpeg.write(to: url(visitID), options: [.atomic, .completeFileProtection])
        #else
        try jpeg.write(to: url(visitID), options: .atomic)
        #endif
    }

    static func load(visitID: String) throws -> Data? {
        do { return try Data(contentsOf: url(visitID)) }
        catch CocoaError.fileReadNoSuchFile { return nil }
    }

    static func remove(visitID: String) throws {
        do { try FileManager.default.removeItem(at: url(visitID)) }
        catch CocoaError.fileNoSuchFile { return }
    }

    /// Only call after a successful personal-journal read, never in demo mode.
    static func prune(keeping visitIDs: Set<String>) throws {
        let keep = Set(visitIDs.map(filename))
        let files: [URL]
        do { files = try FileManager.default.contentsOfDirectory(at: directory, includingPropertiesForKeys: nil) }
        catch CocoaError.fileReadNoSuchFile { return }
        for file in files where file.pathExtension == "jpg" && !keep.contains(file.lastPathComponent) {
            try FileManager.default.removeItem(at: file)
        }
    }
}
