package ptit.code.mang_doi_tuong.j05081;

import java.util.ArrayList;
import java.util.Collections;
import java.util.Scanner;

class MatHang implements Comparable<MatHang> {
    private String ma, ten, donVi;
    private long giaMua, giaBan;

    public MatHang(int ma, String ten, String donVi, long giaMua, long giaBan) {
        this.ma = String.format("MH%03d", ma);
        this.ten = ten;
        this.donVi = donVi;
        this.giaMua = giaMua;
        this.giaBan = giaBan;
    }

    public long getLoiNhuan() {
        return giaBan - giaMua;
    }


    @Override
    public int compareTo(MatHang other) {
        int check = Long.compare(other.getLoiNhuan(), this.getLoiNhuan());
        if(check != 0) return check;

        return this.ma.compareTo(other.ma);
    }

    @Override
    public String toString() {
        return ma + " " + ten + " " + donVi + " " + giaMua + " " + giaBan + " " + getLoiNhuan();
    }
}

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        ArrayList<MatHang> arr = new ArrayList<>();
        int n = Integer.parseInt(sc.nextLine());

        for (int i = 1; i <= n; ++i) {
            MatHang mh = new MatHang(i, sc.nextLine(), sc.nextLine(),
                    Long.parseLong(sc.nextLine()), Long.parseLong(sc.nextLine()));

            arr.add(mh);
        }

        Collections.sort(arr);

        for(MatHang mh : arr) {
            System.out.println(mh);
        }
    }
}
