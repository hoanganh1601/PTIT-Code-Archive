package ptit.classroom.thuc_hanh_02.bai_15;

import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.util.*;

public class Main {
    static class FastScanner {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        StringTokenizer st;
        String next() {
            while (st == null || !st.hasMoreTokens()) {
                try {
                    String line = br.readLine();
                    if (line == null) return null;
                    st = new StringTokenizer(line);
                } catch (Exception e) { return null; }
            }
            return st.nextToken();
        }
        int nextInt() {
            String s = next();
            return s == null ? -1 : Integer.parseInt(s);
        }
    }

    static class Edge {
        int u, v; boolean isA;
        Edge(int u, int v, boolean isA) { this.u = u; this.v = v; this.isA = isA; }
    }

    static Map<String, Integer> classMap = new HashMap<>();
    static int vCount = 0;
    static int getId(String name) {
        return classMap.computeIfAbsent(name, k -> vCount++);
    }

    public static void main(String[] args) {
        FastScanner fs = new FastScanner();
        int n = fs.nextInt(), m = fs.nextInt();
        if (n == -1) return;

        List<Edge> edges = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            int u = getId(fs.next());
            String rel = fs.next();
            int v = getId(fs.next());
            edges.add(new Edge(u, v, rel.equals("is-a")));
        }

        int V = vCount;
        BitSet[] isA = new BitSet[V], reach = new BitSet[V];
        BitSet[] hasDirect = new BitSet[V], hasA = new BitSet[V];
        for (int i = 0; i < V; i++) {
            isA[i] = new BitSet(V); isA[i].set(i);
            reach[i] = new BitSet(V); reach[i].set(i);
            hasDirect[i] = new BitSet(V);
            hasA[i] = new BitSet(V);
        }

        for (Edge e : edges) {
            if (e.isA) isA[e.u].set(e.v);
            reach[e.u].set(e.v);
        }

        for (int k = 0; k < V; k++) {
            for (int i = 0; i < V; i++) {
                if (isA[i].get(k)) isA[i].or(isA[k]);
                if (reach[i].get(k)) reach[i].or(reach[k]);
            }
        }

        for (Edge e : edges) {
            if (!e.isA) hasDirect[e.u].or(reach[e.v]);
        }
        for (int u = 0; u < V; u++) {
            for (int x = 0; x < V; x++) {
                if (reach[u].get(x)) hasA[u].or(hasDirect[x]);
            }
        }

        PrintWriter out = new PrintWriter(System.out);
        for (int q = 1; q <= m; q++) {
            String uName = fs.next(), rel = fs.next(), vName = fs.next();
            Integer u = classMap.get(uName), v = classMap.get(vName);
            boolean res = false;
            if (u != null && v != null) {
                res = rel.equals("is-a") ? isA[u].get(v) : hasA[u].get(v);
            } else if (rel.equals("is-a") && uName.equals(vName)) {
                res = true;
            }
            out.println("Query " + q + ": " + res);
        }
        out.flush();
    }
}
