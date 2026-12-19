"""Validate source numbers, not whether a source entails a generated claim."""
import re

_PATTERN = re.compile(r'\[(\d+(?:\s*[-,]\s*\d+)*)\]')

def normalize_citations(text: str, source_count: int) -> str:
    def replace(match):
        items=[]
        for item in match.group(1).split(','):
            parts=item.strip().split('-')
            if len(parts)==2:
                start,end=(int(x.strip()) for x in parts)
                if start>end or end-start>100: return '[unverified reference removed]'
                items.extend(range(start,end+1))
            else: items.append(int(parts[0].strip()))
        if any(n<1 or n>source_count for n in items): return '[unverified reference removed]'
        return ' '.join(f'[{n}]' for n in dict.fromkeys(items))
    return _PATTERN.sub(replace,text)
