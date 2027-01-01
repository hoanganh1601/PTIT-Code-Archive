package ptit.code.mang_doi_tuong.j05079;

import java.util.*;

class Lop implements Comparable<Lop> {
    private String ma, tenLop, nhomLop, tenGV;

    public Lop(String ma, String tenLop, String nhomLop, String tenGV) {
        this.ma = ma;
        this.tenLop = tenLop;
        this.nhomLop = nhomLop;
        this.tenGV = tenGV;
    }

    public String getTenLop() {
        return tenLop;
    }

    public String getMa() {
        return ma;
    }

    @Override
    public String toString() {
        return nhomLop + " " + tenGV;
    }

    @Override
    public int compareTo(Lop other) {
        return this.nhomLop.compareTo(other.nhomLop);
    }
}

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        HashMap<String, ArrayList<Lop>> map = new HashMap<>();

        int n = Integer.parseInt(sc.nextLine());
        for (int i = 1; i <= n; ++i) {
            String ma = sc.nextLine();
            String ten = sc.nextLine();
            String nhom = sc.nextLine();
            String tenGV = sc.nextLine();

            Lop lop = new Lop(ma, ten, nhom, tenGV);

            if(!map.containsKey(ma)) {
                map.put(ma, new ArrayList<>());
            }
            map.get(ma).add(lop);
        }

        // Sap xep tung ArrrayList cua cach ma
        for (ArrayList<Lop> arr : map.values()) {
            Collections.sort(arr);
        }

        int q = Integer.parseInt(sc.nextLine());
        while(q-- > 0) {
            String ma = sc.nextLine();

            ArrayList<Lop> list = map.get(ma);

            String ten = list.get(0).getTenLop();
            System.out.printf("Danh sach nhom lop mon %s:\n", ten);
            for (Lop tmp : list) {
                if(tmp.getMa().equals(ma)) {
                    System.out.println(tmp);
                }
            }
        }
    }
}
