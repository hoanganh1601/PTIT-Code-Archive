package ptit.code.mang_doi_tuong.j05065;

import java.util.ArrayList;
import java.util.Collections;
import java.util.Scanner;

class NhanVien implements Comparable<NhanVien> {
    private String ma, ten, chucVu, soHieu, heSoLuong;

    public NhanVien(String ma, String ten) {
        this.ma = ma;
        this.ten = ten;

        this.chucVu = ma.substring(0, 2);
        this.heSoLuong = ma.substring(2, 4);
        this.soHieu = ma.substring(4);
    }

    public String getChucVu() {
        return chucVu;
    }

    public void setChucVu(String chucVu) {
        this.chucVu = chucVu;
    }

    @Override
    public int compareTo(NhanVien other) {
        if(other.heSoLuong.compareTo(this.heSoLuong) != 0) {
            return other.heSoLuong.compareTo(this.heSoLuong);
        }
        return this.soHieu.compareTo(other.soHieu);
    }

    @Override
    public String toString() {
        return ten + " " + chucVu + " " + soHieu + " " + heSoLuong;
    }
}

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        ArrayList<NhanVien> arr = new ArrayList<>();
        int n = Integer.parseInt(sc.nextLine());

        int cntGD = 0, cntTP = 0, cntPP = 0;
        for (int i = 1; i <= n; ++i) {
            String ma = sc.next();
            String ten = sc.nextLine().trim();

            String tmp = ma.substring(0, 2);
            NhanVien nv = new NhanVien(ma, ten);

//            int stt = Integer.parseInt(ma.substring(4));
            if(tmp.equals("GD")) {
                if(cntGD >= 1) nv.setChucVu("NV");
                cntGD += 1;
            }

            else if(tmp.equals("TP")) {
                if(cntTP >= 3) nv.setChucVu("NV");
                cntTP += 1;
            }

            else if(tmp.equals("PP")) {
                if(cntPP >= 3) nv.setChucVu("NV");
                cntPP += 1;
            }

            arr.add(nv);
        }

        Collections.sort(arr);

        int q = Integer.parseInt(sc.nextLine());
        while(q-- > 0) {
            String tmp = sc.nextLine();
            for(NhanVien nv : arr) {
                if(nv.getChucVu().equals(tmp)) {
                    System.out.println(nv);
                }
            }
            System.out.println();
        }
    }
}

