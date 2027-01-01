package ptit.code.string.j01020;

import java.util.HashSet;
import java.util.Scanner;
import java.util.Set;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();
        while(test-- > 0) {
            long num = sc.nextLong();
            if(num == 0) {
                System.out.println("Impossible");
                continue;
            }

            long tmp = 1;
            Set<Integer> se = new HashSet<Integer>();

            while(true) {
                long curTmp = num * tmp;
                String k = String.valueOf(curTmp);

                for (char c : k.toCharArray()) {
                    se.add(c - '0');
                }

                if(se.size() == 10) {
                    System.out.println(curTmp);
                    break;
                }

                ++tmp;
            }
        }
    }
}
