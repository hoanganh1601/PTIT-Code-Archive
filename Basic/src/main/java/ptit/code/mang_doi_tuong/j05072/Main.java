package ptit.code.mang_doi_tuong.j05072;

import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.Scanner;

class ThanhPho {
    private String ma, ten;
    private long giaCuoc;

    public ThanhPho(String ma, String ten, long giaCuoc) {
        this.ma = ma;
        this.ten = ten;
        this.giaCuoc = giaCuoc;
    }

    public String getTen() {
        return ten;
    }

    public long getGiaCuoc() {
        return giaCuoc;
    }
}

class CuocGoi implements Comparable<CuocGoi> {
    private String sdt;
    private long soPhut, thanhTien;
    private ThanhPho thanhPho;

    public CuocGoi(String sdt, String batDau, String ketThuc, ThanhPho thanhPho) {
        this.sdt = sdt;
        this.soPhut = cal(ketThuc) - cal(batDau);
        if(sdt.charAt(0) != '0') {
            this.soPhut = (this.soPhut + 3 - 1) / 3;
        }

        this.thanhPho = thanhPho;
        this.thanhTien = thanhPho.getGiaCuoc() * soPhut;
    }

    private long cal(String time) {
        String[] arr = time.trim().split(":");
        return Long.parseLong(arr[0]) * 60 + Long.parseLong(arr[1]);
    }

    @Override
    public String toString() {
        return sdt + " " + thanhPho.getTen() + " " + soPhut + " " + thanhTien;
    }


    @Override
    public int compareTo(CuocGoi other) {
        return Long.compare(other.thanhTien, this.thanhTien);
    }
}


public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        HashMap<String, ThanhPho> map = new HashMap<>();
        int n = Integer.parseInt(sc.nextLine());
        for (int i = 1; i <= n; ++i) {
            String ma = sc.nextLine();
            String ten = sc.nextLine();
            long gia = Long.parseLong(sc.nextLine());

            ThanhPho tp = new ThanhPho(ma, ten, gia);
            map.put(ma, tp);
        }

        ThanhPho noiMang = new ThanhPho("0", "Noi mang", 800);

        int m = Integer.parseInt(sc.nextLine());
        ArrayList<CuocGoi> arr = new ArrayList<>();
        for (int i = 1; i <= m; ++i) {
            String sdt = sc.next(), batDau = sc.next(), ketThuc = sc.next();
            ThanhPho tp;

            if(sdt.charAt(0) == '0') {
                String ma = sdt.substring(1, 3);
                tp = map.get(ma);
            }
            else {
                tp = noiMang;
            }

            arr.add(new CuocGoi(sdt, batDau, ketThuc, tp));
        }

        Collections.sort(arr);
        for (CuocGoi cg : arr) {
            System.out.println(cg);
        }
    }
}
