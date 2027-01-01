package ptit.code.string.j03019;

import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        String s = sc.next();
        char maxChar = 'a';

        StringBuilder res = new StringBuilder();
        for (int i = s.length() - 1; i >= 0; --i){
            char cur = s.charAt(i);

            if(cur >= maxChar) {
                res.append(cur);
                maxChar = cur;
            }
        }

        System.out.println(res.reverse());
        sc.close();
    }
}
