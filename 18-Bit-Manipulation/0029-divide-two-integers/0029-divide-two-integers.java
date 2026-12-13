class Solution {
    public int divide(int dividend, int divisor) {
        // Only overflow case: -2^31 / -1 = 2^31 (exceeds int max)
        if (dividend == Integer.MIN_VALUE && divisor == -1) {
            return Integer.MAX_VALUE;
        }

        // Result is negative if exactly one of them is negative
        boolean negative = (dividend < 0) ^ (divisor < 0);

        // Use long so Math.abs(Integer.MIN_VALUE) doesn't overflow
        long a = Math.abs((long) dividend);
        long b = Math.abs((long) divisor);

        long result = 0;

        while (a >= b) {
            long temp = b;
            long multiple = 1;

            // Double the divisor (left shift) while it still fits in a
            while (a >= (temp << 1)) {
                temp <<= 1;
                multiple <<= 1;
            }

            a -= temp;          // subtract the largest chunk
            result += multiple; // add how many b's that chunk represents
        }

        return negative ? (int) (-result) : (int) result;
    }
}