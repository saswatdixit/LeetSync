import java.util.*;

class Solution {
    public int[] sortItems(int n, int m, int[] group, List<List<Integer>> beforeItems) {

        // Assign unique groups to ungrouped items
        for (int i = 0; i < n; i++) {
            if (group[i] == -1) {
                group[i] = m++;
            }
        }

        List<List<Integer>> itemGraph = new ArrayList<>();
        List<List<Integer>> groupGraph = new ArrayList<>();

        for (int i = 0; i < n; i++)
            itemGraph.add(new ArrayList<>());

        for (int i = 0; i < m; i++)
            groupGraph.add(new ArrayList<>());

        int[] itemIndegree = new int[n];
        int[] groupIndegree = new int[m];

        for (int i = 0; i < n; i++) {
            for (int prev : beforeItems.get(i)) {

                itemGraph.get(prev).add(i);
                itemIndegree[i]++;

                if (group[prev] != group[i]) {
                    groupGraph.get(group[prev]).add(group[i]);
                    groupIndegree[group[i]]++;
                }
            }
        }

        // Sort groups
        List<Integer> groupOrder =
            topoSort(groupGraph, groupIndegree);

        if (groupOrder.size() != m)
            return new int[0];

        // Sort items
        List<Integer> itemOrder =
            topoSort(itemGraph, itemIndegree);

        if (itemOrder.size() != n)
            return new int[0];

        // Collect items group-wise
        List<List<Integer>> groupItems = new ArrayList<>();

        for (int i = 0; i < m; i++)
            groupItems.add(new ArrayList<>());

        for (int item : itemOrder)
            groupItems.get(group[item]).add(item);

        int[] answer = new int[n];
        int index = 0;

        for (int g : groupOrder) {
            for (int item : groupItems.get(g))
                answer[index++] = item;
        }

        return answer;
    }

    private List<Integer> topoSort(
        List<List<Integer>> graph, int[] indegree) {

        Queue<Integer> q = new LinkedList<>();

        for (int i = 0; i < indegree.length; i++) {
            if (indegree[i] == 0)
                q.offer(i);
        }

        List<Integer> result = new ArrayList<>();

        while (!q.isEmpty()) {
            int node = q.poll();
            result.add(node);

            for (int nei : graph.get(node)) {
                indegree[nei]--;

                if (indegree[nei] == 0)
                    q.offer(nei);
            }
        }

        return result;
    }
}