package ptit.code.string.j03020;

import java.util.LinkedHashMap;
import java.util.Map;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        Map<String, Integer> mp = new LinkedHashMap<>();
        int maxLen = -1;
        while(sc.hasNext()) {
            String s = sc.next();
            if(checkPalindrome(s)) {
                if(mp.containsKey(s)) {
                    mp.put(s, mp.get(s) + 1);
                }
                else {
                    mp.put(s, 1);
                }
                maxLen = Math.max(maxLen, s.length());
            }
        }

        for(Map.Entry<String, Integer> entry : mp.entrySet()) {
            if(entry.getKey().length() == maxLen) {
                System.out.println(entry.getKey() + " " + entry.getValue());
            }
        }

        sc.close();
    }

    public static boolean checkPalindrome(String s) {
        int left = 0, right = s.length() - 1;
        while(left < right) {
            if(s.charAt(left) != s.charAt(right)) return false;
            ++left; --right;
        }
        return true;
    }
}
