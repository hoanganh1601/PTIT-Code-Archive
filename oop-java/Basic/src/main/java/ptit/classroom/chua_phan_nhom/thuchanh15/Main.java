package ptit.classroom.chua_phan_nhom.thuchanh15;

import java.io.File;
import java.io.FileNotFoundException;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.Scanner;

class SinhVien {
    private String maSV;
    private String hoTen;
    private String lop;
    private String email;
    private String sdt;

    public SinhVien(String maSV, String hoTen, String lop, String email, String sdt) {
        this.maSV = maSV;
        this.hoTen = hoTen;
        this.lop = lop;
        this.email = email;
        this.sdt = "0" + sdt;
    }

    public String getHoTen() {
        return hoTen;
    }

    public String getSdt() {
        return sdt;
    }
}

class DoAn implements Comparable<DoAn> {
    private String maSV;
    private String tenSV;
    private String tenGV;
    private String tenDoAn;
    private String sdt;

    public DoAn(String maSV, String tenSV, String tenGV, String tenDoAn, String sdt) {
        this.maSV = maSV;
        this.tenSV = tenSV;
        this.tenGV = tenGV;
        this.tenDoAn = tenDoAn;
        this.sdt = sdt;
    }

    @Override
    public int compareTo(DoAn other) {
        return this.maSV.compareTo(other.maSV);
    }

    @Override
    public String toString() {
        return maSV + " " + tenSV + " " + tenGV + " " + tenDoAn + " " + sdt;
    }
}

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner scDanhSach = new Scanner(new File("DANHSACH.in"));
        HashMap<String, SinhVien> mapSinhVien = new HashMap<>();

        while (scDanhSach.hasNextLine()) {
            String maSV = scDanhSach.nextLine().trim();
            if (maSV.isEmpty()) continue;
            String hoTen = scDanhSach.nextLine().trim();
            String lop = scDanhSach.nextLine().trim();
            String email = scDanhSach.nextLine().trim();
            String sdt = scDanhSach.nextLine().trim();

            mapSinhVien.put(maSV, new SinhVien(maSV, hoTen, lop, email, sdt));
        }
        scDanhSach.close();

        Scanner scHuongDan = new Scanner(new File("HUONGDAN.in"));
        ArrayList<DoAn> danhSachDoAn = new ArrayList<>();

        if (scHuongDan.hasNextLine()) {
            int soGiangVien = Integer.parseInt(scHuongDan.nextLine().trim());

            for (int i = 0; i < soGiangVien; i++) {
                String dongGV = scHuongDan.nextLine().trim();
                int lastSpace = dongGV.lastIndexOf(' ');
                String tenGV = dongGV.substring(0, lastSpace);
                int soDoAn = Integer.parseInt(dongGV.substring(lastSpace + 1));

                for (int j = 0; j < soDoAn; j++) {
                    String maSV = scHuongDan.next();
                    String tenDoAn = scHuongDan.nextLine().trim();

                    SinhVien sv = mapSinhVien.get(maSV);
                    if (sv != null) {
                        danhSachDoAn.add(new DoAn(maSV, sv.getHoTen(), tenGV, tenDoAn, sv.getSdt()));
                    }
                }
            }
        }
        scHuongDan.close();

        Collections.sort(danhSachDoAn);
        for (DoAn doAn : danhSachDoAn) {
            System.out.println(doAn);
        }
    }
}
