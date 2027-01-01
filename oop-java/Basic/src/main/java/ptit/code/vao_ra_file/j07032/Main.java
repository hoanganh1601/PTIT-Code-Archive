package ptit.code.vao_ra_file.j07032;

import java.io.*;
import java.util.ArrayList;

public class Main {

    private static final int MAX = 1000001;

    private static boolean check(int num) {
        String s = String.valueOf(num);
        int len = s.length();

        if(len <= 1 || len % 2 == 0) return false;

        for (char x : s.toCharArray()) {
            if((x - '0') % 2 == 0) return false;
        }

        int left = 0, right = len - 1;
        while(left < right) {
            if(s.charAt(left) != s.charAt(right)) return false;
            ++left; --right;
        }
        return true;
    }

    public static void main(String[] args) throws IOException, ClassNotFoundException {
        ObjectInputStream ois1 = new ObjectInputStream(new BufferedInputStream(new FileInputStream("DATA1.in")));
        ArrayList<Integer> list1 = (ArrayList<Integer>) ois1.readObject();
        ois1.close();

        ObjectInputStream ois2 = new ObjectInputStream(new BufferedInputStream(new FileInputStream("DATA2.in")));
        ArrayList<Integer> list2 = (ArrayList<Integer>) ois2.readObject();
        ois2.close();

        int[] cnt1 = new int[MAX];
        int[] cnt2 = new int[MAX];

        for (int x : list1) cnt1[x] += 1;
        for (int x : list2) cnt2[x] += 1;

        int count = 0;

        for (int i = 10; i < MAX; ++i) {
            if(cnt1[i] > 0 && cnt2[i] > 0 && check(i)) {
                System.out.println(i + " " + (cnt1[i] + cnt2[i]));
                ++count;
            }

            if(count == 10) break;
        }
    }
}
