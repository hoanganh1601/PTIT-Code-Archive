package ptit.code.vao_ra_file.j07034;

import java.io.File;
import java.io.FileNotFoundException;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Scanner;

class MonHoc implements Comparable<MonHoc> {
    private String ma, ten;
    private int soTin;

    public MonHoc(String ma, String ten, int soTin) {
        this.ma = ma;
        this.ten = ten;
        this.soTin = soTin;
    }

    @Override
    public String toString() {
        return ma + " " + ten + " " + soTin;
    }

    @Override
    public int compareTo(MonHoc other) {
        return this.ten.compareTo(other.ten);
    }
}

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc = new Scanner(new File("MONHOC.in"));
        int n = Integer.parseInt(sc.nextLine());
        ArrayList<MonHoc> mh = new ArrayList<>();
        for (int i = 1; i <= n; ++i) {
            mh.add(new MonHoc(sc.nextLine().trim(), sc.nextLine().trim(), Integer.parseInt(sc.nextLine().trim())));
        }

        Collections.sort(mh);
        for (MonHoc m : mh) {
            System.out.println(m);
        }
    }
}
