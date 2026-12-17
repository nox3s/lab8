#include <iostream>
#include <windows.h>
#include "array_module.h"

using namespace std;

// Функция вывода массива
void printArray(vector<int> array) {
    for (int i = 0; i < array.size(); i++) {
        cout << array[i] << " ";
    }
    cout << endl;
}

int main() {
    SetConsoleCP(CP_UTF8); //для корректной работы с русскими буквами в консоли
    SetConsoleOutputCP(CP_UTF8);

    vector<int> array = {73, 503, 108, 67, 444};

    cout << "Исходный массив: ";
    printArray(array);

    cout << "Индекс числа 67: " << search(67, array) << endl;

    cout << "Индекс числа 999: " << search(999, array) << endl;

    cout << "Сортировка по возрастанию: ";
    printArray(sorting(array));

    cout << "Сортировка по убыванию: ";
    printArray(sorting(array, true));

    cout << "Четные числа: ";
    printArray(filtration(array));

    return 0;
}