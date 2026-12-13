class Solution {
    public List<String> restoreIpAddresses(String s) {
        List<String> res = new ArrayList<>();
        if (s.length() < 4 || s.length() > 12) return res;
        backtrack(s, 0, new ArrayList<>(), res);
        return res;
    }

    private void backtrack(String s, int start, List<String> parts, List<String> res) {
        int segsLeft = 4 - parts.size();
        int remaining = s.length() - start;

        // prune: remaining digits must fit remaining segments
        if (remaining < segsLeft || remaining > segsLeft * 3) return;

        if (segsLeft == 0) {
            res.add(String.join(".", parts));
            return;
        }

        for (int len = 1; len <= 3 && start + len <= s.length(); len++) {
            String seg = s.substring(start, start + len);
            if (!isValid(seg)) continue;
            parts.add(seg);
            backtrack(s, start + len, parts, res);
            parts.remove(parts.size() - 1);   // undo choice
        }
    }

    private boolean isValid(String seg) {
        if (seg.length() > 1 && seg.charAt(0) == '0') return false; // leading zero
        return Integer.parseInt(seg) <= 255;
    }
}