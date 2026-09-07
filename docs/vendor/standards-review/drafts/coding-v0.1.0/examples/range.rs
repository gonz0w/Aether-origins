// SPDX-License-Identifier: BSD-2-Clause
//! Bounds arithmetic for a fictional u32 format; no memory access or authority.

/// Empty ranges at `total` are valid. This does not establish buffer lifetime.
fn range_allowed(total: u32, offset: u32, count: u32) -> bool {
    offset <= total && count <= total - offset
}

#[test]
fn boundary_cases() {
    let cases = [
        (0, 0, 0, true),
        (8, 8, 0, true),
        (8, 9, 0, false),
        (8, 3, 5, true),
        (8, 3, 6, false),
        (4, u32::MAX, 1, false),
        (u32::MAX, u32::MAX, 0, true),
        (u32::MAX, 0, u32::MAX, true),
        (u32::MAX, 1, u32::MAX, false),
    ];
    for (total, offset, count, expected) in cases {
        assert_eq!(range_allowed(total, offset, count), expected);
    }
}
