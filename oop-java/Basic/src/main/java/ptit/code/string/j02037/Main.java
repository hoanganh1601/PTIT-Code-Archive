package ptit.code.string.j02037;

import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();
        sc.nextLine();

        while(test-- > 0) {
            String line = sc.nextLine().trim();
            String[] parts = line.split("\\s+");

            int total = parts.length;
            int cntOdd = 0, cntEven = 0;

            for (String tmp : parts) {
                int num = Integer.parseInt(tmp);
                if(num % 2 == 0) ++cntEven;
                else ++cntOdd;
            }

            if(total % 2 == 0 && cntEven > cntOdd) System.out.println("YES");
            else if(total % 2 == 1 && cntOdd > cntEven) System.out.println("YES");
            else System.out.println("NO");
        }

        sc.close();
    }
}
