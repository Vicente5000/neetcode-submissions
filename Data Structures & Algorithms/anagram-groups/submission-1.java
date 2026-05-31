class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        List<List<String>> res = new ArrayList();
        int z = 0;
        
       HashMap<Integer,String> map = new HashMap();

        for(int i = 0; i != strs.length; i++){
            char[] temp = strs[i].toCharArray();
            Arrays.sort(temp);
            map.put(i, new String(temp));
        }

        Map<String, List<String>> groupedKeys = new HashMap<>();
        for (Map.Entry<Integer, String> entry : map.entrySet()) {
            groupedKeys.computeIfAbsent(entry.getValue(), k -> new ArrayList<>()).add(strs[entry.getKey()]);
        }
        res.addAll(groupedKeys.values());
        return res;
    }
}