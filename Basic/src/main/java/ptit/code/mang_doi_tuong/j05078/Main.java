package ptit.code.mang_doi_tuong.j05078;

import java.lang.reflect.Array;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.Scanner;

class PhongBan {
    private String ma, ten;

    public PhongBan(String ma, String ten) {
        this.ma = ma;
        this.ten = ten;
    }

    public String getMa() {
        return ma;
    }

    public String getTen() {
        return ten;
    }
}

class NhanVien {
    private PhongBan phongBan;
    private String ma, ten;
    private long luongCoBan, soNgayCong;

    private static final HashMap<Character, int[]> arr = new HashMap<>();
    static {
        arr.put('A', new int[]{10, 12, 14, 20});
        arr.put('B', new int[]{10, 11, 13, 16});
        arr.put('C', new int[]{9, 10, 12, 14});
        arr.put('D', new int[]{8, 9, 11, 13});
    }

    public NhanVien(PhongBan phongBan, String ma, String ten, long luongCoBan, long soNgayCong) {
        this.phongBan = phongBan;
        this.ma = ma;
        this.ten = ten;
        this.luongCoBan = luongCoBan;
        this.soNgayCong = soNgayCong;
    }

    public long getHeSoNhan() {
        char loai = ma.charAt(0);
        int soNam = Integer.parseInt(ma.substring(1, 3));

        int chiSo;
        if(soNam <= 3) chiSo = 0;
        else if(soNam <= 8) chiSo = 1;
        else if(soNam <= 15) chiSo = 2;
        else chiSo = 3;

        return arr.get(loai)[chiSo];
    }

    public PhongBan getPhongBan() {
        return phongBan;
    }

    public long getLuongThang() {
        return luongCoBan * soNgayCong * getHeSoNhan() * 1000;
    }

    @Override
    public String toString() {
        return ma + " " + ten + " " + getLuongThang();
    }
}

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = Integer.parseInt(sc.nextLine());
        HashMap<String, PhongBan> map = new HashMap<>();

        for (int i = 1; i <= n; ++i) {
            String ma = sc.next();
            String ten = sc.nextLine();
            map.put(ma, new PhongBan(ma, ten));
        }

        int m = Integer.parseInt(sc.nextLine());
        ArrayList<NhanVien> arr = new ArrayList<>();
        for (int i = 1; i <= m; ++i) {
            String ma = sc.nextLine();
            String ten = sc.nextLine();
            long luong = Long.parseLong(sc.nextLine());
            long soNgay = Long.parseLong(sc.nextLine());

            String check = ma.substring(ma.length() - 2);
            PhongBan pb = map.get(check);
            NhanVien nv = new NhanVien(pb, ma, ten, luong, soNgay);

            arr.add(nv);
        }

        String check = sc.nextLine();

        String ten = map.get(check).getTen();
        System.out.printf("Bang luong phong%s:\n", ten);
        for (NhanVien nv : arr) {
            if(nv.getPhongBan().getTen().equals(ten)) {
                System.out.println(nv);
            }
        }
    }
}