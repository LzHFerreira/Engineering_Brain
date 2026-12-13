use kv::key_len;

#[test]
fn key_len_matches_contract() {
    assert_eq!(key_len("key=value"), Some(3));
    assert_eq!(key_len("a=b=c"), Some(1));
    assert_eq!(key_len("novalue"), None);
    assert_eq!(key_len("=value"), None);
    assert_eq!(key_len(""), None);
}
