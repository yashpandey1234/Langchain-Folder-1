# **----------------Lang chain---------------------------**   





lama index, haystack--------------------------------



##### **------------------------------------Video  3------------------------------------------------------**

##### 

suppose you have a pdf and you read that pdf and want to ask question from that pdf  to clarify the doubt



example of pdf chatbot

 

###### **user query---->semantic search---->pdf stored in dB--->System query consist(pages + user query)---->brain---->final output.**

###### 

semantic search-- we understand assumption (go to the particular page text ke meaning ke basis pe search) of linear search



natural language undstanding------nlu



semantic search-- overall flow--



Rag based ka example |

                     ^

\[pdf-->upload-->aws s3-- doc loader--pdf---divide into pages---each page ko embedding(vector) mai store--- store all in database---]-- flow semantic search



user query --- embeding--->semantic search on upper | database go to screenshot ---



the main challenging part is



1\. to structure the brain(nlu+text generation) solve by llm

2\. computation power take cost--solve by Api

###### 

###### **manage all 5 component \[aws s3]-->\[doc loader]-->\[embeddings]-->\[database]-->\[system query]-->\[LLm]-->\[final output] manage all into a signal pipeline become tough when you change single**

###### 

###### **where Lang chain comes into picture**

###### 

benefit of Lang chain----------------------------------------------------------------------------------------------------------------



concept of chains

model agnostic development

complete ecosystem

memory and state handling



###### **what we can you build------------------------------------------------------------------------------------------------------------------------**

###### 

###### **conversational chatbot**

###### **ai knowledge assistants**

###### **ai agents**

###### **workflow automation**

###### **summerisation/ research helpers**

###### **chatgpt problem is not to upload very large file so we make summeriser personal for you**

###### 

other framework

lamaindex,, haystack







###### **video 4------------------------------------------------------------------------------------------------------------------------------------------**

###### 



###### **components of Lang chain**

###### 

###### **Models**

###### **Prompts**

###### **Chains**

###### **Memory**

###### **Indexes**

###### **Agents**



###### **1. Models--**models is a interface through which you interacts

with ai models



###### **2.Prompts--**you give description about the problem, type of prompts--dynamic \& resuable prompts, role based prompts, few shot prompting

###### 

###### **3.chains--**chains automatically ek stage ke output ko dusare stage ka input bana deta hai so mannually code likhane ke jarorrat nahi padti. basically pipeline banata hai

###### parallel chain, conditional chain



###### **4.Indexes--** iske 4 component -- doc loader, text spiltter, vector store(embedding), retrivers (pdf chatbot wala example)

###### indexes connect your aplication to external knowledge source

###### 

###### **5.Memory--** llm api calls are stateless so Lang chain have a memory so where we store prev data

###### llm api calls are independent



**different type of memory**-------



Conversation Buffer memory--store all message

conversation buffer window memory--last interaction ko store

summarizer based memory--summerise karke store

custom memory



###### **6.** **Ai Agents--** ai agents basically chatbot with super powers

###### 

###### **llms have nlu+ text generation**



&nbsp;                              ai agent have---



                               **reasoning capability**

*                                 **tools**



###### **prompts are two types**



1.text based--

2.multimodel prompts----like image plus sound plus video





###### **message are three type for chatbot building**

###### 

###### 1.system message

###### 2.human message

###### 3.ai message











##### **video 5----------------------------------------------------------------------------------------------------------------------------------------------**

##### 

###### **Models ----- have 2 type 1.language modells (text to output-mai text dega)ex llms,,, chat modells**

###### **|**

###### **|**

###### **|**

###### **2.embedding models (text to output mai vector dega) it help in semantic search**



###### language models--closed source--open ai, gemini, cluade

###### language models--open source--hugging face





same as for embedding



language models type 2 type ke hote hai-----llms, chat models

llm ---- it is used for raw text generation.

llms are replaced by chat models. it is older models are not used more.  no built in memory. no understand role etc

ex.. gpt3, lama-2,misteral 7b, opt 1.38



###### chat models-- it is specialized for conversational tasks.

###### it takes sequence of inputs return chat messages as outputs



chat models are fine tuned on chat datasets . support conversation history

 understand system, role etc

ex....gpt 4, cluade, misteral -instruct.

use case-- conversational ai , ai tutors, chatbots



json schema tab use karkte hai jab pura project ek language mai banaya ja raha ho



we only focus on pydentic form -----












##### **video 6----------------------------------------------------------------------------------------------------------------------------------------**

##### 

##### **output  parser in langchain**

###### 

output parser help karte hai ke llm model output ko structure format mai de

output parser basically help karta hai unn llm ko jo structure output nahi dete toh ye structure output dilata hai

json output parser biggest flow is it does not give schema or proper structure so we use structure output parser

Lang chain is like big library which contain all the element but langchain core  is small which contain reusable library



structure output parser ka biggest flows ke data validation nahi ho sakta toh hum pydantic output parser use karte hai



##### 

##### **video 7----------------------------------------------------------------------------------------------------------------------------------------**

###### 

###### 

###### **chains in langchain------------------------------------------**



###### **1.Simple chain0------**



prompt---> give to llm---->llm give output

chains helps to create pipeline







### **       ----------->  |   <-------this is called pipe operator or Lang chain expression language (LEL)**







chain.getgraph().printascii()



###### 

###### **2.Sequential chain0---------------------------------**



topic----llm---report---llm----summary



###### **3.Parallel chain-------------------------------------------**

###### 

###### **document-----> notes generate -and - generate quiz-show to user**



105 gb after ollama download  93.9 gb-----to the final 86.6

runnable parallel ke help se multiple chains ko ek sath run kara sakte ho



###### **4.Conditional chain-----------------------------------------------------------------\\**

###### 

real time mai logic ko implement karne ke liye we use lambda function

conditional chain like if else statement



runnable lambda ko ek chain ke Tarah use kar sakte ho







###### 

###### **Langchain runnable-----------------------------video 8-------------------------------------------------------**

###### 

###### runnable part 1



llm mai jitane bhi component the unhe staderise tarkeke se alag alag bat hota tha toh langchain ne ek component banaya runnable jisse koi llm se internaly connect ho sakta ho plus ek ka output dusare ke liye input ka kaam karta hai

###### to standarise all the component so that they talk with each other in stander format like invoke function

###### 

###### 

###### **Lang chain-------------------------- video 9--------------------------------------------------------------------------------**

###### 

###### 

###### **runnable part 2**

###### **types of runnable**



**1.task specific**

**2.runnable primitives**

**3.runnable sequence---ek ke bad ek runnable**

**4.runnable parallel---ek sath do runnable**

**5.runnable passthrough---means jo input wahi output**

**6.runnable lambda --- convert pyhton function into runnable usko bad vo kisi bhi chain ka part ban sakta hai \\**

**7.runnable branch--- it depends on the condition then according to condition next step hoga**





runnable branch (

   (phali if condition)

   (dusari if condition or default condition)



)





#### **\[lcel---->Lang chain expression language   or \[ r1|r2 ] === r1 pipe r2  ]**





##### 

##### **langchain-------------video 10------------------------------------------------------------------**

##### 

##### 

##### **Rag ------ rag based application------>**

###### basically banaye jate hai personal data pe banaye gaye chatbot jo personal data pe train hote hai



metadata means storing all other information kab kaise(file or pdf) kaha se file aayi

text loader--- basically ek list of document object deta hai



###### **document object -----** ke sath do chije hoti hai page content plus metadata  (Page Content +++  Meta Data  )



###### **pypdf loader** --har ek page ko read karta hai aur plus pdf content ko read karta hai and convert into document object

###### 

###### 

document object main hai



###### 

###### **directory loader** ------load the folder 

###### **Eager Loading (load())**-------load() method PDF ke saare pages ek saath read karke memory mein load kar deta hai.

###### **Lazy Loading (lazy\_load())**------lazy\_load() ek generator return karta hai jo pages ko ek-ek karke load karta hai.





###### 

###### **langchain video 11-----------------------------------------------------------------------------------------------------------------------------**

###### 

###### **text spiliters-----------------------------------------------------**

###### 



large text ko lo divide karo text ko and text ke embeddings banao abb jo query hai uski embedding banao aur compare karo query ke embedding ko all other small embedding se

optimizing computational resources--



types



###### 1.length based text spiliting-----------------------------------------------------------------------------------------------

###### 

chunk mai divide karna text ko

chunk overlap do chunk ke beech mai kitane character overlap ho rahe hai

chunk overlap ke help se jo length based spiliting mai jo word cut ho rahe the unko liya ja sakta hai



###### 2.Very Popular text spiliting **text structure based----recursive character text spiliting-----------------------------------**

###### 

###### order of breaking the paragraph into chunks------------------------------------------

###### for paragraph \\n\\n for line change \\n and word ke liye '\_' "" character ke liye

###### 

###### 

###### chunk wali url ke link ------------------------------------------------------------------------------------------------------------------------------------

###### 

###### https://chunkviz.up.railway.app/





https://docs.langchain.com/oss/python/integrations/document\_loaders      langchain website url



###### 

###### **---------------------------------------------Lang chain video 12 ---------------------------------------------------------**

###### 

###### 

###### **vector stores----**

###### basically keyword matching ke place pe embeddings generate kara ke compare karna do similar type ke chiz ko

###### 



vector stores vs vector database





###### vector stores basically focus on storage and retrivals

###### vector database focus on distributed system plus

###### backup plus acid propererties

###### 

###### vector database effectively vector stores hi hota hai bus vector database mai extra features hote hai

###### 



###### **Langchain \_ video\_13--retrievers-----------------------------------------------------------------------------**

###### 

query---fun----multiple doc object



###### **types of retrievers--------------**



###### Wikipedia retrievers

###### Vector Store Retriever 

###### MultiQuery Retriever 

###### Self-Query Retriever

###### BM25 Retriever

###### Ensemble Retriever 



sabse zyada practical RAG projects me use hote hain.



search engine retrievers ke Tarah kaam kar raha hai



it is also not a document loader it is a retrievers not a document loader



#### **----\[Faiss]---------->Facebook AI Similarity Search--->Ye ek vector database/library hai jo embeddings ko store aur search karne ke liye use hoti hai.**





how i stay healthy abb llm ander hi ander multiple question generate karta hai phir un sab question ko mila ke answer deta hai

ye basically ambiguous query like how i stay healthy qus ke apane aap hi multiple question generate karta hai retriever relvant answer  khoj ke deta hai



contextual compression retriever



ye retriever unn document pe lagate hai jo document bade document pe lagate hai llm bade document ko compress karke keval relevant chije ko hi return karta hai





retrievers basically system ke performance ko improve karne ke liye banaye jate hai jisse system proper acche se work kare



###### langchain retrievers url    https://docs.langchain.com/oss/python/integrations/retrievers

###### 

###### 





##### **langchain video 14----------------------------------------------------------------------**

##### **RAG  ----retrieval augmented generation   part 1-----------------------------------------**

##### 

###### **llm problem-------------------**

###### hallucinations in ai means llm give confidently wrong output to the user query



llm not give answer on private data -----1

llm not give answer on current data -----2

llm sometimes give wrong answer which is not available on trained model this is called hallucinations ----3

###### 

###### all 3 problem is solve by fine tuning in fine tuning we take the pretrain data and train on small domain specific dataset



###### student ----llm

###### engineering----pretrain

###### company ke training ----fine tuning---type ----supervised fine tuning(label data)----continued pre training(unsupervised or unlabel train)

###### 

###### 

###### **fine tuning problem-----**



llm train cost--1

strong tech engg---2

naya information aa raha---3



###### abb in context learning in teen problem ko solve karta hai---by learning fron the same type of example which is given in prompt

###### also known as few shot prompting





llm models are few shot learners



student see video 14 we give both to llm lecture part plus also question query dono bhejana hi -----rag kahalata hai

basically



###### RAG---------------------

###### give both transcript part and query part both\\

###### 

query plus context -----is given as a prompt to llm and llm give response



##### **rag is a information retrieval part plus text generation part**

##### 

context or idexing flow is



1.document ingestion

2.text chunking

3.embedding generation

4\. storage into vector store all these 4 act as external knowledge base

###### 

###### **indexing**

###### **retrieval**

###### **augmentation**

###### **generation**









###### **Langchain video 15 ----Rag part 2----------------------------------------------------------------------------------------------------------------------------------------------**

###### 

###### **youtube chatbot banayenge iss video mai jisse jo bhi video rahega usse related question puch sakte ho plus pricular topc ko explain plus**

###### **qus ask wheather the topic i in the video or not**

###### 

###### 

improvements in llm

answer with citation means answer kis part se diya hai

gaurd railing ----means llm ulta sedha answer na de





###### 

###### **Langchain video 16---------------------tools in langchain------------------------------------------------------------------------------------------**

###### 





###### Lang chain tools URL  https://docs.langchain.com/oss/python/integrations/tools

###### ---

###### https://docs.langchain.com/oss/python/integrations/tools/google\_search

###### 



##### **tool ======++++ tool calling +++++======= agents**

##### **llm have think (reasoning) +++ speak**

##### 

###### tools is mechanism so that we can give hands and leg to llm

###### tools are nothing but act as function which can interact with llm

###### reasoning and decision making is handle by llm llm perform thinking and speaking operation

###### 



### &nbsp;                 **LLM   ++++    Tools =====Agent**

###         **LLM + Tools + Reasoning + Memory (optional)= AI Agent**

###### 

###### Tools are also a runnable it have its own invoke function like runnable

###### tools are present in two format

###### 

###### built in tools

###### Custom tools





how to make customs tool



custom tool is a tool that you define yourself using function ke help se



Toolkit is basically combination of multiple tools

it help reusability



###### **Langchain video\_17 --tool calling in langchain------------------------------------------------------------------------------------------------------------------------------------**



###### Tool Binding--is where we register tool with llm

###### 

###### **each tool carry**

###### 

###### **name**

###### **description**

###### **schema**



tool calling

it is the process where llm decides during conversation or task wheather needs to use a specific tools and generate a stru op with



name

schema



in tool calling llm not execute the tool only advise tool particular



tool execution

tool message tab milata hai when we execute the tool



###### exchange currancy converter

######  

###### "2dc3af1d5dca807006257013  -----api key"""""""""""""""""""""""""""""""""""""""""""""""""""""""

###### https://api.weatherstack.com/current?access\_key=654bd7a37acbbae1161f487aa70598f4\&query={city}'

###### 

###### 

###### **Langchain Agent \_\_Video\_\_18----------------------------------------------------------------------------------------------------------------------------------------**

###### 

###### **AI Agent ------Planning A Goa Trip With help Of Ai Agent**

###### 

So All The Task Is Perform By An Ai Agent

like



#### **Key Components of an AI Agent**

#### 

#### **Goal – What it is trying to accomplish.**

#### **Memory – Stores relevant information.**

#### **Reasoning – Decides what to do next.**

#### **Tools – Uses apps, websites, databases, or APIs.**

#### **Actions – Performs tasks in the real or digital world.**

#### 

#### **AI Agent===== LLM    +++    TOOLS ----which help to perform action**

#### 



###### AI Agent Are Goal Driven ,,  Autonomous Planning ,,,  Tool Using ,,, Context Aware ,,, Adaptive  nutshell it is a intelligent system which can execute a given goal itself and give final output

##### 

##### React means reasoning plus action  and it is a design pattern which is use by LLM.

##### 

react main thing perform

###### 

###### **like**

###### **thought**

###### **action**

###### **observation** -- agent executor is guy which take responsibility to run this loop



thought trace contain answer of first loop

langchain hub is GitHub for prompts

hwchase17/react is a prompt

agent scratchpad basically maintain the memory after each loop



agent executar run the loop and execute the tool take the result































 

