package ptit.code.vao_ra_file.j07031;

import java.io.*;
import java.util.ArrayList;
import java.util.Arrays;

public class Main {

    private static final int MAX = 1000001;
    private static boolean[] isPrime = new boolean[MAX];

    private static void sieve() {
        Arrays.fill(isPrime, true);
        isPrime[0] = false;
        isPrime[1] = false;

        for (int i = 2; i * i < MAX; ++i) {
            if(isPrime[i]) {
                for (int j = i * i; j < MAX; j += i) {
                    isPrime[j] = false;
                }
            }
        }
    }

    public static void main(String[] args) throws IOException, ClassNotFoundException {
        ObjectInputStream ois = new ObjectInputStream(new BufferedInputStream(new FileInputStream("DATA1.in")));
        ArrayList<Integer> list1 = (ArrayList<Integer>) ois.readObject();
        ois.close();

        ObjectInputStream ois1 = new ObjectInputStream(new BufferedInputStream(new FileInputStream("DATA2.in")));
        ArrayList<Integer> list2 = (ArrayList<Integer>) ois1.readObject();
        ois1.close();

        sieve();

        boolean[] a = new boolean[MAX];
        boolean[] b = new boolean[MAX];

        for (int x : list1) {
            if(isPrime[x]) {
                a[x] = true;
            }
        }

        for (int x : list2) {
            if(isPrime[x]) {
                b[x] = true;
            }
        }

        for (int n = 2; n < 500000; ++n) {
            int m = 1000000 - n;
            if(a[n] && a[m] && !b[n] && !b[m]) {
                System.out.println(n + " " + m);
            }
        }
    }
}
