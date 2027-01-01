package ptit.code.string.j03024;

import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();
        while(test-- > 0) {
            String s = sc.next();
            int choice = check(s);
            if(choice == 1) System.out.println("INVALID");
            else if (choice == 2) System.out.println("NO");
            else if (choice == 3) System.out.println("YES");
        }
    }

    // 1: INVALID, 2: NO, 3: YES
    public static int check(String s) {
        if(s.charAt(0) == '0') return 1;
        int cntLe = 0;
        int sz = s.length();
        for (int i = 0; i < sz; ++i) {
            if(Character.isDigit(s.charAt(i)) == false) return 1;
            int num = Character.getNumericValue(s.charAt(i));
            if(num % 2 == 1) ++cntLe;
        }

        int cntChan = sz - cntLe;
        if(sz % 2 == 1 && cntLe > cntChan) return 3;
        if(sz % 2 == 0 && cntChan > cntLe) return 3;

        return 2;
    }
}
