
import java.util.HashMap;

class Solution {
    public boolean checkSubarraySum(int[] nums, int k) {

        HashMap<Long, Integer> map = new HashMap<>();

        long sum = 0;

        map.put(0L, -1);

        for (int i = 0; i < nums.length; i++) {

            sum += nums[i];

            long remainder;

            if (k == 0) {
                remainder = sum;
            } else {
                remainder = sum % k;
            }

            if (map.containsKey(remainder)) {

                int previousIndex = map.get(remainder);

                if (i - previousIndex >= 2) {
                    return true;
                }

            } else {
                map.put(remainder, i);
            }
        }

        return false;
    }
}
