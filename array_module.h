#pragma once //защита от повоторного включения заголовочного файла
#include <vector>

int search(int find, std::vector<int> array);

std::vector<int> sorting(std::vector<int> array, bool reverse = false);

std::vector<int> filtration(std::vector<int> array); //возвращает массив, содержащий только чётные числа