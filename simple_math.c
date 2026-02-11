/* Simple C program demonstrating compilation to assembly
 * This shows how the assembly code students wrote in Weeks 1-2
 * is exactly what the compiler generates from C code.
 * 
 * Compile with: gcc -S simple_math.c -o simple_math.s
 * This produces assembly output similar to what students handwrote
 */

#include <stdio.h>

// A simple function that adds two numbers and doubles the result
int double_sum(int a, int b) {
    int sum = a + b;
    int result = sum * 2;
    return result;
}

int main() {
    int x = 5;
    int y = 3;
    int answer = double_sum(x, y);
    
    printf("double_sum(%d, %d) = %d\n", x, y, answer);
    
    return 0;
}
