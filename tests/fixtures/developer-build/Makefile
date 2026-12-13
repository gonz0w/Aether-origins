# SPDX-License-Identifier: BSD-2-Clause
# Future native fixture. Bind CC, AR and RANLIB to the selected SDK tools.
program: main.o libanswer.a
	$(CC) $(LDFLAGS) -o $@ main.o libanswer.a

libanswer.a: answer.o
	$(AR) rc $@ $<
	$(RANLIB) $@

main.o answer.o: %.o: %.c answer.h
	$(CC) $(CPPFLAGS) $(CFLAGS) -c $< -o $@
