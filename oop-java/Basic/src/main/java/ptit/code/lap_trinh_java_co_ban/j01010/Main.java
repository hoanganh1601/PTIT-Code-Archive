package ptit.code.lap_trinh_java_co_ban.j01010;

import java.util.Scanner;

public class Main {

    private static void convert(String num) {
        char arr[] = num.toCharArray();
        boolean valid = true;

        for (int i = 0; i < arr.length; ++i) {
            if(arr[i] == '8' || arr[i] == '9') arr[i] = '0';
            else if(arr[i] == '0' || arr[i] == '1') continue;
            else {
                valid = false;
                break;
            }
        }

        if(!valid) {
            System.out.println("INVALID");
            return;
        }

        int pos = 0;
        while(pos < arr.length && arr[pos] == '0') {
            ++pos;
        }

        if(pos == arr.length) {
            System.out.println("INVALID");
            return;
        }

        for (int i = pos; i < arr.length; ++i) {
            System.out.print(arr[i]);
        }
        System.out.println();
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();

        while (test-- > 0) {
            String num = sc.next();
            convert(num);
        }

        sc.close();
    }
}
