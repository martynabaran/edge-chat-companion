import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { Textarea } from "@/components/ui/textarea";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { ScrollArea } from "@/components/ui/scroll-area";
import { Badge } from "@/components/ui/badge";
import { Loader2, Send, Cpu } from "lucide-react";
import { toast } from "sonner";

interface Message {
  role: "user" | "assistant";
  content: string;
  timestamp: Date;
  responseTime?: number;
}

// interface ModelMetadata {
//   architecture: string;
//   model_name: string;
//   model_params: string;
//   quantization_version: string;
// }
interface ModelMetadata {
  model_file: string;
  model_file_name: string;
  model_name: string;
  params: string;
  model_type: string;
  version: string;
  quantization: string;
  format: string;
  architecture: string;
  context_length: number | string;
  num_layers: number | string;
}

const models = [
  { value: "llama-2-7b", label: "Llama 2 7B Chat (Q2_K)" },
  { value: "tinyllama-1.1b", label: "TinyLlama 1.1B Chat (Q2_K)" },
];

const Index = () => {
  const [selectedModel, setSelectedModel] = useState<string>("");
  const [prompt, setPrompt] = useState<string>("");
  const [messages, setMessages] = useState<Message[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [apiUrl] = useState("http://localhost:5000"); // Python Flask backend URL
  const [modelMetadata, setModelMetadata] = useState<ModelMetadata | null>(null);

  const handleSend = async () => {
    if (!selectedModel) {
      toast.error("Please select a model first");
      return;
    }
    if (!prompt.trim()) {
      toast.error("Please enter a prompt");
      return;
    }

    const userMessage: Message = {
      role: "user",
      content: prompt,
      timestamp: new Date(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setIsLoading(true);
    setPrompt("");

    try {
      const startTime = Date.now();
      const response = await fetch(`${apiUrl}/generate`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          model: selectedModel,
          prompt: prompt,
        }),
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();
      const endTime = Date.now();
      const responseTime = (endTime - startTime) / 1000;

      const assistantMessage: Message = {
        role: "assistant",
        content: data.response,
        timestamp: new Date(),
        responseTime,
      };

      setMessages((prev) => [...prev, assistantMessage]);
      setModelMetadata(data.metadata);
      toast.success(`Response generated in ${responseTime.toFixed(2)}s`);
    } catch (error) {
      console.error("Error:", error);
      toast.error("Failed to connect to backend. Make sure Flask server is running on port 5000.");
    } finally {
      setIsLoading(false);
    }
  };

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-background via-background to-muted p-4 md:p-8">
      <div className="max-w-7xl mx-auto space-y-6">
        {/* Header */}
        <div className="text-center space-y-2">
          <div className="flex items-center justify-center gap-2">
            <Cpu className="h-8 w-8 text-primary" />
            <h1 className="text-4xl font-bold tracking-tight">Edge LLM Chat</h1>
          </div>
          <p className="text-muted-foreground">
            Run local language models on your edge device
          </p>
        </div>

        {/* Controls */}
        <Card className="border-2">
          <CardHeader>
            <CardTitle className="text-lg">Model Configuration</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="space-y-2">
              <label className="text-sm font-medium">Select Model</label>
              <Select value={selectedModel} onValueChange={setSelectedModel}>
                <SelectTrigger>
                  <SelectValue placeholder="Choose a model..." />
                </SelectTrigger>
                <SelectContent>
                  {models.map((model) => (
                    <SelectItem key={model.value} value={model.value}>
                      {model.label}
                    </SelectItem>
                  ))}
                </SelectContent>
              </Select>
            </div>

            {selectedModel && (
              <Badge variant="secondary" className="w-fit">
                Active: {models.find((m) => m.value === selectedModel)?.label}
              </Badge>
            )}
          </CardContent>
        </Card>

        {/* Main Content Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Chat Area */}
          <Card className="border-2 lg:col-span-2">
          <CardHeader>
            <CardTitle className="text-lg">Conversation</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <ScrollArea className="h-[400px] pr-4">
              {messages.length === 0 ? (
                <div className="flex items-center justify-center h-full text-muted-foreground">
                  <p>No messages yet. Start chatting below!</p>
                </div>
              ) : (
                <div className="space-y-4">
                  {messages.map((message, index) => (
                    <div
                      key={index}
                      className={`flex ${
                        message.role === "user" ? "justify-end" : "justify-start"
                      }`}
                    >
                      <div
                        className={`max-w-[80%] rounded-lg p-4 ${
                          message.role === "user"
                            ? "bg-primary text-primary-foreground"
                            : "bg-muted"
                        }`}
                      >
                        <p className="text-sm whitespace-pre-wrap">{message.content}</p>
                        <div className="flex items-center gap-2 mt-2 text-xs opacity-70">
                          <span>{message.timestamp.toLocaleTimeString()}</span>
                          {message.responseTime && (
                            <Badge variant="outline" className="text-xs">
                              {message.responseTime.toFixed(2)}s
                            </Badge>
                          )}
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </ScrollArea>

            {/* Input Area */}
            <div className="space-y-2">
              <Textarea
                placeholder="Type your prompt here... (Press Enter to send, Shift+Enter for new line)"
                value={prompt}
                onChange={(e) => setPrompt(e.target.value)}
                onKeyPress={handleKeyPress}
                disabled={isLoading}
                className="min-h-[100px] resize-none"
              />
              <div className="flex justify-end">
                <Button
                  onClick={handleSend}
                  disabled={isLoading || !selectedModel}
                  className="gap-2"
                >
                  {isLoading ? (
                    <>
                      <Loader2 className="h-4 w-4 animate-spin" />
                      Generating...
                    </>
                  ) : (
                    <>
                      <Send className="h-4 w-4" />
                      Send
                    </>
                  )}
                </Button>
              </div>
            </div>
          </CardContent>
        </Card>

        {/* Model Info Panel */}
        <Card className="border-2">
          <CardHeader>
            <CardTitle className="text-lg">Model Information</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            {modelMetadata ? (
              <div className="space-y-3">
                {/* <div className="space-y-1">
                  <p className="text-sm font-medium text-muted-foreground">Architecture</p>
                  <p className="text-sm font-mono bg-muted px-3 py-2 rounded">{modelMetadata.architecture}</p>
                </div>
                <div className="space-y-1">
                  <p className="text-sm font-medium text-muted-foreground">Model Name</p>
                  <p className="text-sm font-mono bg-muted px-3 py-2 rounded">{modelMetadata.model_name}</p>
                </div>
                <div className="space-y-1">
                  <p className="text-sm font-medium text-muted-foreground">Parameters</p>
                  <p className="text-sm font-mono bg-muted px-3 py-2 rounded">{modelMetadata.model_params}</p>
                </div>
                <div className="space-y-1">
                  <p className="text-sm font-medium text-muted-foreground">Quantization</p>
                  <p className="text-sm font-mono bg-muted px-3 py-2 rounded">{modelMetadata.quantization_version}</p>
                </div> */}
                {/* Model Name */}
        <div className="space-y-1">
          <p className="text-sm font-medium text-muted-foreground">Model Name</p>
          <p className="text-sm font-mono bg-muted px-3 py-2 rounded">
            {modelMetadata.model_name}
          </p>
        </div>

        {/* Architecture
        <div className="space-y-1">
          <p className="text-sm font-medium text-muted-foreground">Architecture</p>
          <p className="text-sm font-mono bg-muted px-3 py-2 rounded">
            {modelMetadata.architecture}
          </p>
        </div> */}

        {/* Parameters */}
        <div className="space-y-1">
          <p className="text-sm font-medium text-muted-foreground">Parameters</p>
          <p className="text-sm font-mono bg-muted px-3 py-2 rounded">
            {modelMetadata.params}
          </p>
        </div>

        {/* Model Type */}
        <div className="space-y-1">
          <p className="text-sm font-medium text-muted-foreground">Model Type</p>
          <p className="text-sm font-mono bg-muted px-3 py-2 rounded">
            {modelMetadata.model_type}
          </p>
        </div>

        {/* Version */}
        <div className="space-y-1">
          <p className="text-sm font-medium text-muted-foreground">Version</p>
          <p className="text-sm font-mono bg-muted px-3 py-2 rounded">
            {modelMetadata.version}
          </p>
        </div>

        {/* Quantization */}
        <div className="space-y-1">
          <p className="text-sm font-medium text-muted-foreground">Quantization</p>
          <p className="text-sm font-mono bg-muted px-3 py-2 rounded">
            {modelMetadata.quantization}
          </p>
        </div>

        {/* Context Length */}
        <div className="space-y-1">
          <p className="text-sm font-medium text-muted-foreground">Context Length</p>
          <p className="text-sm font-mono bg-muted px-3 py-2 rounded">
            {modelMetadata.context_length}
          </p>
        </div>

        {/* Layers
        <div className="space-y-1">
          <p className="text-sm font-medium text-muted-foreground">Number of Layers</p>
          <p className="text-sm font-mono bg-muted px-3 py-2 rounded">
            {modelMetadata.num_layers}
          </p>
        </div> */}
              </div>
            ) : (
              <div className="flex items-center justify-center h-32 text-muted-foreground">
                <p className="text-sm text-center">Model info will appear here after generating a response</p>
              </div>
            )}
          </CardContent>
        </Card>
        </div>
      </div>
    </div>
  );
};

export default Index;
