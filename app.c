#include <stdio.h>

int main() {
    char name[100];
    int a, b;
    printf("Welcome to DevOps C App\n");
    printf("Enter your name: ");
    scanf("%99s", name);
    printf("Hello, %s!\n", name);

    printf("Enter two numbers to add: ");
    scanf("%d %d", &a, &b);
    printf("Sum: %d\n", a + b);

    return 0;
}
