package ptit.code.string.j03006;

import java.util.Scanner;

public class Main {
    public static boolean checkValid(String num) {
        int left = 0, right = num.length() - 1;
        while(left < right) {
            int leftVal = num.charAt(left) - '0';
            int rightVal = num.charAt(right) - '0';
            if(leftVal % 2 == 1 || rightVal % 2 == 1) return false;

            if(num.charAt(left) != num.charAt(right)) return false;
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
