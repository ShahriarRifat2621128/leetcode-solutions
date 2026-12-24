/*
 * LeetCode 1. Two Sum (Easy)
 * Given an array of integers nums and an integer target,
 * return indices of the two numbers such that they add up to target.
 * Example: nums = [2,7,11,15], target = 9 -> [0,1]
 */
#include <stdio.h>
#include <stdlib.h>

int* twoSum(int* nums, int numsSize, int target, int* returnSize) {
    *returnSize = 2;
    int* ans = malloc(2 * sizeof(int));
    for (int i = 0; i < numsSize; i++) {
        for (int j = i + 1; j < numsSize; j++) {
            if (nums[i] + nums[j] == target) {
                ans[0] = i;
                ans[1] = j;
                return ans;
            }
        }
    }
    ans[0] = -1;
    ans[1] = -1;
    return ans;
}

int main() {
    int nums[] = {2, 7, 11, 15};
    int returnSize;
    int* ans = twoSum(nums, 4, 9, &returnSize);
    printf("[%d, %d]\n", ans[0], ans[1]);
    free(ans);
    return 0;
}
