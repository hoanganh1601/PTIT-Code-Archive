package ptit.code.collection.j08028;

import java.io.*;
import java.util.*;

public class Main {
    private static long solve(int[] a, int n) {
        int[] left = new int[n];
        int[] right = new int[n];

        int[] stack = new int[n];
        int top = -1;

        // Tìm phần tử nhỏ hơn gần nhất bên trái
        for (int i = 0; i < n; ++i) {
            while (top >= 0 && a[stack[top]] >= a[i]) {
                --top;
            }

            left[i] = (top == -1) ? -1 : stack[top];

            stack[++top] = i;
        }

        top = -1;

        // Tìm phần tử nhỏ hơn gần nhất bên phải
        for (int i = n - 1; i >= 0; --i) {
            while (top >= 0 && a[stack[top]] >= a[i]) {
                --top;
            }

            right[i] = (top == -1) ? n : stack[top];

            stack[++top] = i;
        }

        // Tính diện tích lớn nhất
        long res = 0;

        for (int i = 0; i < n; ++i) {
            long area = (long) a[i] * (right[i] - left[i] - 1);

            res = Math.max(res, area);
        }

        return res;
    }

    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));

        StringTokenizer st = new StringTokenizer(br.readLine());

        int m = Integer.parseInt(st.nextToken());
        int n = Integer.parseInt(st.nextToken());

        int[] a = new int[n];

        st = new StringTokenizer(br.readLine());

        for (int i = 0; i < n; ++i) {
            a[i] = Integer.parseInt(st.nextToken());
        }

        // Tính diện tích màu vàng
        long res = solve(a, n);

        // Chuyển sang chiều cao màu xanh
        for (int i = 0; i < n; ++i) {
            a[i] = m - a[i];
        }

        // Tính diện tích màu xanh
        res = Math.max(res, solve(a, n));

        System.out.println(res);
    }
}
