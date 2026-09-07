/* SPDX-License-Identifier: BSD-2-Clause */
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>

/* Arithmetic only: callers still own lifetime, pointer and authority checks.
 * An empty range at total is valid. Inputs are a fictional 32-bit format.
 */
static bool range_allowed(uint32_t total, uint32_t offset, uint32_t count)
{
    return offset <= total && count <= total - offset;
}

int main(void)
{
    static const struct {
        uint32_t total;
        uint32_t offset;
        uint32_t count;
        bool expected;
    } cases[] = {
        {0, 0, 0, true},
        {8, 8, 0, true},
        {8, 9, 0, false},
        {8, 3, 5, true},
        {8, 3, 6, false},
        {4, UINT32_MAX, 1, false},
        {UINT32_MAX, UINT32_MAX, 0, true},
        {UINT32_MAX, 0, UINT32_MAX, true},
        {UINT32_MAX, 1, UINT32_MAX, false},
    };

    for (size_t i = 0; i < sizeof(cases) / sizeof(cases[0]); ++i) {
        if (range_allowed(cases[i].total, cases[i].offset, cases[i].count) !=
            cases[i].expected) {
            fprintf(stderr, "FAIL: range case %zu\n", i);
            return 1;
        }
    }
    return puts("PASS: 9 C range cases") < 0 ? 1 : 0;
}
