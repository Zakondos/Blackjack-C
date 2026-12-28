#include <stdio.h>
#include <stdbool.h>

//clang blackjack.c -o b

//Take command

//Game loop

//Main interface
bool mainInterFace() {
    bool flag = false;
    printf("%d\n", flag);
    flag = true;
    return flag;
}

int main() {
    //Main interface
    if (mainInterFace() == true) return 0; //Call to Main interface
    return 0;
}