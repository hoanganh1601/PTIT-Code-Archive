package ptit.code.string.j03023;

import java.util.HashMap;
import java.util.Map;
import java.util.Scanner;

public class Main {
    private static Map<Character, Integer> mp = new HashMap<>();

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        mp.put('I', 1);
        mp.put('V', 5);
        mp.put('X', 10);
        mp.put('L', 50);
        mp.put('C', 100);
        mp.put('D', 500);
        mp.put('M', 1000);

        int test = sc.nextInt();
        while(test-- > 0) {
            String s = sc.next();
            long num = 0;

            for (int i = 0; i < s.length() - 1; ++i) {
                if(mp.get(s.charAt(i)) < mp.get(s.charAt(i + 1))) {
                    num -= mp.get(s.charAt(i));
                }
                else {
                    num += mp.get(s.charAt(i));
                }
            }
            num += mp.get(s.charAt(s.length() - 1));

            System.out.println(num);
        }
    }
}
