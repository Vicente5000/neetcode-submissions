class Solution {
    public boolean isAnagram(String s, String t) {
        HashMap<Character, Integer> ts = new HashMap();
        HashMap<Character, Integer> tt = new HashMap();

        if(s.length() != t.length()){
            return false;
        }

        for(int i = 0; i != s.length(); i++){
            if(ts.containsKey(s.charAt(i))){
                ts.put(s.charAt(i),ts.get(s.charAt(i)) + 1);
            } else {
                ts.put(s.charAt(i),1);
            }
        }

        for(int i = 0; i != t.length(); i++){
            if(tt.containsKey(t.charAt(i))){
                tt.put(t.charAt(i),tt.get(t.charAt(i)) + 1);
            } else {
                tt.put(t.charAt(i),1);
            }
        }

        for(Map.Entry<Character,Integer> entry : ts.entrySet()) {
            if(!entry.getValue().equals(tt.get(entry.getKey()))){
                return false;
            }
        }

        return true;
    }
}
