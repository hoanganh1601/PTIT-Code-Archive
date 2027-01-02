package ptit.code.vao_ra_file.j07048;

import java.io.*;
import java.util.*;

class SanPham implements Comparable<SanPham> {
    private String ma, ten;
    private long giaBan;
    private int baoHanh;

    public SanPham(String ma, String ten, long giaBan, int baoHanh) {
        this.ma = ma;
        this.ten = ten;
        this.giaBan = giaBan;
        this.baoHanh = baoHanh;
    }

    @Override
    public int compareTo(SanPham o) {
        if (this.giaBan != o.giaBan) {
            return Long.compare(o.giaBan, this.giaBan);
        }

        return this.ma.compareTo(o.ma);
    }

    @Override
    public String toString() {
        return ma + " " + ten + " " + giaBan + " " + baoHanh;
    }
}

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc = new Scanner(new File("SANPHAM.in"));

        int n = Integer.parseInt(sc.nextLine().trim());

        ArrayList<SanPham> arr = new ArrayList<>();

        for (int i = 0; i < n; ++i) {
            arr.add(new SanPham(
                    sc.nextLine().trim(),
                    sc.nextLine().trim(),
                    Long.parseLong(sc.nextLine().trim()),
                    Integer.parseInt(sc.nextLine().trim())
            ));
        }

        Collections.sort(arr);

        for (SanPham x : arr) {
            System.out.println(x);
        }

        sc.close();
    }
}
