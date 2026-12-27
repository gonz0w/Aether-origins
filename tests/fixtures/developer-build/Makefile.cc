# SPDX-License-Identifier: BSD-2-Clause
program: main.o libanswer.a
	/bin/cc main.o libanswer.a -o program
libanswer.a: answer.o
	/bin/cc -ar answer.o -o libanswer.a
main.o: main.c answer.h
	/bin/cc -c main.c answer.h -o main.o
answer.o: answer.c answer.h
	/bin/cc -c answer.c answer.h -o answer.o
