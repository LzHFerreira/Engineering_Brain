//! Minimal key=value helpers mirroring modules/kvc.
#![forbid(unsafe_code)]

/// Returns the byte length of the key before the first '=', or None if '=' is missing or the key is empty.
pub fn key_len(text: &str) -> Option<usize> {
    match text.find('=') {
        Some(0) | None => None,
        Some(i) => Some(i),
    }
}
