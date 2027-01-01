package ptit.code.vao_ra_file.j07029;

import java.io.*;
import java.util.*;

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
        ObjectInputStream ois = new ObjectInputStream(new BufferedInputStream(new FileInputStream("DATA.in")));
        ArrayList<Integer> arr = (ArrayList<Integer>) ois.readObject();
        ois.close();

        sieve();
        int[] list = new int[MAX];
        Arrays.fill(list, 0);
        for (int x : arr) {
            if(isPrime[x]) {
                list[x] += 1;
            }
        }

        int cnt = 0;

        for (int i = MAX - 1; i >= 2; --i) {
            if(list[i] > 0) {
                System.out.println(i + " " + list[i]);
                cnt += 1;
            }

            if(cnt == 10) break;
        }
    }
}
