package ptit.code.mang_doi_tuong.j05075;

import java.util.*;

class HocSinh{
    private String ma, ten, lop;
    private int chuyenCan;

    public HocSinh(String ma, String ten, String lop) {
        this.ma = ma;
        this.ten = ten;
        this.lop = lop;
    }

    public void setChuyenCan(int chuyenCan) {
        this.chuyenCan = chuyenCan;
    }

    public int getChuyenCan() {
        return chuyenCan;
    }

    public String getLop() {
        return lop;
    }

    @Override
    public String toString() {
        return ma + " " + ten + " " + lop + " " + chuyenCan;
    }
}

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = Integer.parseInt(sc.nextLine());
        LinkedHashMap<String, HocSinh> map = new LinkedHashMap<>();

        for (int i = 1; i <= n; ++i) {
            String ma = sc.nextLine();
            String ten = sc.nextLine();
            String lop = sc.nextLine();
            map.put(ma, new HocSinh(ma, ten, lop));
        }
        ArrayList<HocSinh> arr = new ArrayList<>(map.values());

        for (int i = 1; i <= n; ++i) {
            String ma = sc.next();
            String diemDanh = sc.next();

            int cntM = 0, cntV = 0;
            for (int j = 0; j < diemDanh.length(); ++j)  {
                if(diemDanh.charAt(j) == 'm') cntM += 1;
                else if(diemDanh.charAt(j) == 'v') cntV += 1;
            }
            int res = cntM + cntV * 2;

            int ans = 10 - res;
            if(ans < 0) ans = 0;

            HocSinh hs = map.get(ma);
            hs.setChuyenCan(ans);
        }

        String check = sc.next();

        for (HocSinh hs : arr) {
            if(hs.getLop().equals(check)) {
                if(hs.getChuyenCan() != 0) {
                    System.out.println(hs);
                }
                else {
                    System.out.println(hs + " KDDK");
                }
            }
        }
    }
}
