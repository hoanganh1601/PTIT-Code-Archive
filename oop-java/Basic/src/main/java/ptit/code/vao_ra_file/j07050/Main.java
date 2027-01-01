package ptit.code.vao_ra_file.j07050;

import java.io.*;
import java.util.*;

class MatHang implements Comparable<MatHang> {
    private String ma, ten, nhomHang;
    private double giaMua, giaBan, loiNhuan;

    public MatHang(int id, String ten, String nhomHang,
                   double giaMua, double giaBan) {
        this.ma = String.format("MH%02d", id);
        this.ten = ten;
        this.nhomHang = nhomHang;
        this.giaMua = giaMua;
        this.giaBan = giaBan;

        this.loiNhuan = giaBan - giaMua;
    }

    @Override
    public int compareTo(MatHang o) {
        return Double.compare(o.loiNhuan, this.loiNhuan);
    }

    @Override
    public String toString() {
        return ma + " " + ten + " " + nhomHang + " " + String.format(Locale.US, "%.2f", loiNhuan);
    }
}

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc = new Scanner(new File("MATHANG.in"));

        int n = Integer.parseInt(sc.nextLine().trim());

        ArrayList<MatHang> arr = new ArrayList<>();

        for (int i = 1; i <= n; ++i) {
            arr.add(new MatHang(
                    i,
                    sc.nextLine().trim(),
                    sc.nextLine().trim(),
                    Double.parseDouble(sc.nextLine().trim()),
                    Double.parseDouble(sc.nextLine().trim())
            ));
        }

        Collections.sort(arr);

        for (MatHang x : arr) {
            System.out.println(x);
        }

        sc.close();
    }
}
