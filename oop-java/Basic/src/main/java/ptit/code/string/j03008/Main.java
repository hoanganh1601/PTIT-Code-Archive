package ptit.code.string.j03008;

import java.util.Scanner;

public class Main {
    public static boolean checkValid(String num) {
        int left = 0, right = num.length() - 1;
        while(left <= right) {
            if(num.charAt(left) != num.charAt(right)) return false;
            int val = num.charAt(left) - '0';
            if(val != 2 && val != 3 && val != 5 && val != 7) return false;
            ++left; --right;
        }

        return true;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();

        while(test-- > 0) {
            String num = sc.next();
            if(checkValid(num)) System.out.println("YES");
            else System.out.println("NO");
        }

        sc.close();
    }
}
