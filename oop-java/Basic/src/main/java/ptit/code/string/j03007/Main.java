package ptit.code.string.j03007;

import java.util.Scanner;

public class Main {
    public static boolean checkValid(String num) {

        if(num.charAt(0) != '8'|| num.charAt(num.length() - 1) != '8') return false;

        int left = 0, right = num.length() - 1;
        int total = 0;
        while(left < right) {
            int leftVal = num.charAt(left) - '0';
            int rightVal = num.charAt(right) - '0';
            if(num.charAt(left) != num.charAt(right)) return false;
            total += leftVal + rightVal;
            ++left; --right;
        }

        // important
        if (left == right) {
            total += num.charAt(left) - '0';
        }

        return total % 10 == 0;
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
