int missingNumber(int* nums, int numsSize) {
      long long n = numsSize;
      long long sum = n * (n + 1) / 2;
      for (int i = 0; i < numsSize; i++) sum -= nums[i];
      return (int)sum;
}
