#include "array_module.h"

using namespace std;

// Поиск элемента в массиве
int search(int find, vector<int> array) {
    for (int i = 0; i < array.size(); i++) {
        if (array[i] == find) {
            return i;
        }
    }
    return -1;
}

// Сортировка массива
vector<int> sorting(vector<int> array, bool reverse) {
    for (int i = 0; i < array.size(); i++) {
        for (int j = i + 1; j < array.size(); j++) {
            if ((!reverse && array[i] > array[j]) || (reverse && array[i] < array[j])) {
                int temp = array[i];
                array[i] = array[j];
                array[j] = temp;
            }
        }
    }
    return array;
}

// Фильтрация массива: оставляем чётные числа
vector<int> filtration(vector<int> array) {
    vector<int> result;
    for (int i = 0; i < array.size(); i++) {
        if (array[i] % 2 == 0) {
            result.push_back(array[i]);
        }
    }
    return result;
}