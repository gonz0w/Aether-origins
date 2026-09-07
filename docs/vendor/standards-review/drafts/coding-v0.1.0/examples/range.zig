// SPDX-License-Identifier: BSD-2-Clause
const std = @import("std");

/// Arithmetic only; buffer lifetime and authority are separate obligations.
fn rangeAllowed(total: u32, offset: u32, count: u32) bool {
    return offset <= total and count <= total - offset;
}

test "empty, exact-end, out-of-range and overflow boundaries" {
    const Case = struct { total: u32, offset: u32, count: u32, expected: bool };
    const maximum = std.math.maxInt(u32);
    const cases = [_]Case{
        .{ .total = 0, .offset = 0, .count = 0, .expected = true },
        .{ .total = 8, .offset = 8, .count = 0, .expected = true },
        .{ .total = 8, .offset = 9, .count = 0, .expected = false },
        .{ .total = 8, .offset = 3, .count = 5, .expected = true },
        .{ .total = 8, .offset = 3, .count = 6, .expected = false },
        .{ .total = 4, .offset = maximum, .count = 1, .expected = false },
        .{ .total = maximum, .offset = maximum, .count = 0, .expected = true },
        .{ .total = maximum, .offset = 0, .count = maximum, .expected = true },
        .{ .total = maximum, .offset = 1, .count = maximum, .expected = false },
    };
    for (cases) |case| {
        try std.testing.expectEqual(case.expected, rangeAllowed(case.total, case.offset, case.count));
    }
}
