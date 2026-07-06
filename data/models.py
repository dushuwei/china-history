"""
中国历史数据模型
"""
from dataclasses import dataclass
from typing import List, Optional
from datetime import datetime


@dataclass
class Dynasty:
    """朝代数据模型"""
    id: str
    name: str
    start_year: int
    end_year: int
    capital: str
    founder: str
    description: str
    culture: List[str]
    technology: List[str]
    famous_people: List[str]
    major_events: List[str]

    @property
    def duration(self) -> int:
        """朝代持续时间"""
        return self.end_year - self.start_year

    @property
    def period(self) -> str:
        """时期分类"""
        if self.start_year < -2070:
            return "远古时代"
        elif self.start_year < -221:
            return "先秦时期"
        elif self.start_year < 220:
            return "秦汉时期"
        elif self.start_year < 589:
            return "魏晋南北朝"
        elif self.start_year < 960:
            return "隋唐时期"
        elif self.start_year < 1368:
            return "宋元时期"
        elif self.start_year < 1912:
            return "明清时期"
        else:
            return "近现代"


@dataclass
class HistoricalEvent:
    """历史事件数据模型"""
    id: str
    title: str
    year: int
    dynasty: str
    category: str  # 政治、军事、经济、文化、科技
    description: str
    impact: str
    related_people: List[str]
    related_events: List[str]
    significance: int  # 1-5 重要程度


@dataclass
class HistoricalFigure:
    """历史人物数据模型"""
    id: str
    name: str
    birth_year: Optional[int]
    death_year: Optional[int]
    dynasty: str
    title: str  # 职位/身份
    category: str  # 政治家、军事家、文学家等
    biography: str
    achievements: List[str]
    famous_quotes: List[str]
    related_events: List[str]


@dataclass
class CulturalAchievement:
    """文化成就数据模型"""
    id: str
    name: str
    year: int
    dynasty: str
    category: str  # 文学、艺术、科技、哲学
    description: str
    significance: str
    legacy: str


@dataclass
class Quiz:
    """测验题目数据模型"""
    id: str
    question: str
    type: str  # choice, truefalse, fill, sort
    options: Optional[List[str]]
    answer: str
    explanation: str
    difficulty: int  # 1-5
    category: str
    dynasty: str
    points: int
