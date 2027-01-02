package ptit.code.vao_ra_file.j07045;

import java.io.*;
import java.util.*;

class LoaiPhong implements Comparable<LoaiPhong> {
    private String ma, ten, donGia, phiPhucVu;

    public LoaiPhong(String s) {
        String[] a = s.trim().split("\\s+");

        this.ma = a[0];
        this.ten = a[1];
        this.donGia = a[2];
        this.phiPhucVu = a[3];
    }

    @Override
    public int compareTo(LoaiPhong o) {
        return this.ten.compareTo(o.ten);
    }

    @Override
    public String toString() {
        return ma + " " + ten + " " + donGia + " " + phiPhucVu;
    }
}

public class Main {
    public static void main(String[] args) throws IOException {
        ArrayList<LoaiPhong> ds = new ArrayList<>();
        Scanner in = new Scanner(new File("PHONG.in"));
        int n = Integer.parseInt(in.nextLine());

        while (n-- > 0) {
            ds.add(new LoaiPhong(in.nextLine()));
        }

        Collections.sort(ds);

        for (LoaiPhong tmp : ds) {
            System.out.println(tmp);
        }
    }
}