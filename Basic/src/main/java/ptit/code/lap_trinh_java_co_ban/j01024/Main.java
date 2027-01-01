package ptit.code.lap_trinh_java_co_ban.j01024;

import java.util.Scanner;

public class Main {
    private static boolean checkValid(String num) {
        char arr[] = num.toCharArray();
        for (int i = 0; i < num.length(); ++i) {
            if(arr[i] != '0' && arr[i] != '1' && arr[i] != '2') {
                return false;
            }
        }

        return true;
    }

    public static void main(String[] args){
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();

        while(test-- > 0) {
            String num = sc.next();
            if(checkValid(num)) System.out.println("YES");
            else System.out.println("NO");
        }
    }
}
