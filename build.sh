#!/bin/bash
set -e

mkdir -p build

clang++ src/mutator/ast_mutator.cpp \
    -o build/ast_mutator \
    -std=c++17 \
    -I/usr/lib/llvm-21/include \
    -L/usr/lib/llvm-21/lib \
    `llvm-config --cxxflags --ldflags --system-libs --libs` \
     /usr/lib/llvm-21/lib/libclang-cpp.so.21.1	
echo "Build complete"
