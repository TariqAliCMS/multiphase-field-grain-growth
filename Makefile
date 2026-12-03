CC      ?= gcc
CFLAGS  ?= -O2 -Wall
BIN     := bin/mpf

all: $(BIN)

# main.c #includes the other .c files (single translation unit)
$(BIN): src/*.c src/header.h
	@mkdir -p bin
	$(CC) $(CFLAGS) src/main.c -lm -o $@

clean:
	rm -rf bin

.PHONY: all clean
